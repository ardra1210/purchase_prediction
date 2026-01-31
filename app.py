from flask import Flask, render_template, request, redirect, url_for
import pandas as pd
import os

app = Flask(__name__)
basedir = os.path.abspath(os.path.dirname(__file__))
app.config['UPLOAD_FOLDER'] = os.path.join(basedir, 'static', 'uploads')

if not os.path.exists(app.config['UPLOAD_FOLDER']):
    os.makedirs(app.config['UPLOAD_FOLDER'])

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    if 'history_file' not in request.files or 'cart_file' not in request.files:
        return redirect(request.url)
    
    history_file = request.files['history_file']
    cart_file = request.files['cart_file']
    
    if history_file.filename == '' or cart_file.filename == '':
        return redirect(request.url)

    if history_file and cart_file:
        history_path = os.path.join(app.config['UPLOAD_FOLDER'], history_file.filename)
        cart_path = os.path.join(app.config['UPLOAD_FOLDER'], cart_file.filename)
        
        history_file.save(history_path)
        cart_file.save(cart_path)

        # Read CSVs (handle encoding)
        try:
            history_df = pd.read_csv(history_path)
            cart_df = pd.read_csv(cart_path)
        except UnicodeDecodeError:
            history_df = pd.read_csv(history_path, encoding='ISO-8859-1')
            cart_df = pd.read_csv(cart_path, encoding='ISO-8859-1')

        # Ensure required columns exist
        # Expected History: CustomerID, Product (TransactionID optional)
        # Expected Cart: CustomerID, Product
        
        results = []
        
        # Analyze for each customer in the cart
        cart_customers = cart_df['CustomerID'].unique()
        
        for customer_id in cart_customers:
            cust_cart = cart_df[cart_df['CustomerID'] == customer_id]
            cust_history = history_df[history_df['CustomerID'] == customer_id]
            
            total_transactions = cust_history['TransactionID'].nunique() if 'TransactionID' in cust_history.columns else len(cust_history)
            
            # If transactions are not marked, assume each row is a purchase instance? 
            # Better to assume TransactionID exists for accurate 'per visit' probability.
            # If no TransactionID, we'll calculate based on total items purchased (Item Freq / Total Items).
            
            has_transaction_id = 'TransactionID' in cust_history.columns
            
            for _, row in cust_cart.iterrows():
                product = row['Product']
                
                # Calculate User Probability
                if not cust_history.empty:
                    product_purchases = cust_history[cust_history['Product'] == product].shape[0]
                    
                    if has_transaction_id and total_transactions > 0:
                        user_prob = (product_purchases / total_transactions) * 100
                    elif total_transactions > 0:
                        # Fallback: Frequency relative to total items bought (less accurate for "next visit" prob)
                        user_prob = (product_purchases / len(cust_history)) * 100 
                    else:
                        user_prob = 0.0
                else:
                    user_prob = 0.0

                results.append({
                    'CustomerID': customer_id,
                    'Product': product,
                    'UserProbability': round(user_prob, 2),
                    'PreviouslyBought': product_purchases if not cust_history.empty else 0
                })
        
        results_df = pd.DataFrame(results)
        
        return render_template('results.html', tables=[results_df.to_html(classes='data', index=False)], titles=results_df.columns.values)

if __name__ == '__main__':
    app.run(debug=True, port=5003)
