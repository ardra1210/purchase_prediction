# Purchase Prediction Using Customer Purchase History

## Project Overview
This project is a Flask-based data analytics application that predicts the likelihood of a customer purchasing products currently present in their cart based on their historical purchase behavior. The system uses an explainable, frequency-based approach instead of complex machine learning models, making it suitable for academic evaluation and viva presentations.

## Objective
The objective of this project is to analyze customer purchase history and estimate the probability of a customer buying specific products. The system provides customer-wise purchase insights that help in understanding buying patterns and repeat purchase behavior.

## Approach
The project follows a user-centric probability estimation approach:
- Purchase probability is calculated using historical purchase frequency.
- If transaction-level data is available, probability is calculated per visit.
- If transaction data is not available, probability is calculated using overall item frequency.
- The approach is simple, transparent, and easy to interpret.

## Input Data

### Purchase History CSV
Expected columns:
CustomerID, TransactionID (optional), Product

Example:
CustomerID,TransactionID,Product
C1,T1,Milk
C1,T2,Bread

### Cart CSV
Expected columns:
CustomerID, Product

Example:
CustomerID,Product
C1,Milk
C1,Cheese

## Output
The system generates a table containing the following details:
- CustomerID
- Product
- User Purchase Probability (percentage)
- Number of times the product was previously purchased

This output helps identify frequently purchased products and products with high repeat-buy probability.

## Technologies Used
- Python
- Flask
- Pandas
- HTML and CSS (Jinja templates)

## How to Run the Project

1. Create and activate a virtual environment:
python -m venv .venv
source .venv/bin/activate

2. Install required dependencies:
pip install flask pandas

3. Run the application:
python app.py

4. Open the application in a web browser:
http://127.0.0.1:5003

## Use Cases
- Customer purchase behavior analysis
- Personalized product prediction
- Retail analytics
- CRM and loyalty analysis
- Academic mini-project demonstration

## Limitations
- The model does not consider time-based purchasing patterns.
- It does not use collaborative filtering or machine learning models.
- Predictions are based only on individual customer history.

## Future Enhancements
- Incorporate time-decay weighting for recent purchases
- Integrate association rule mining
- Add visualizations for probability analysis
- Extend the system into a recommendation engine

## Academic Relevance
This project demonstrates the practical application of data analytics concepts using real-world data. The explainable approach makes it suitable for academic submissions and viva examinations.

## Author
Ardra Sunil

## Conclusion
The purchase prediction system provides a simple and effective method to estimate customer buying behavior using historical data. Its transparency and ease of interpretation make it ideal for learning-based and academic implementations.
