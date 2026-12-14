House Price Prediction Using Machine Learning
Project Overview
House Price Prediction is a Machine Learning-based web application developed using Python and Flask. It predicts the estimated price of a house based on important property features such as area, number of bedrooms, and location rating.

The project uses a Linear Regression model to analyze the relationship between property features and house prices and generate price predictions.

  Objectives
- Predict house prices using Machine Learning.
- Analyze the relationship between house area, bedrooms, and location rating.
- Build a user-friendly web interface.
- Integrate a trained Machine Learning model with Flask.

Technologies Used
- Python
- Pandas
- NumPy
- Scikit-learn
- Flask
- HTML
- CSS
- Machine Learning – Linear Regression

 Features
- Enter house area in square feet.
- Select the number of bedrooms.
- Provide a location rating from 1 to 5.
- Generate an estimated house price.
- Interactive and responsive web interface.
- Reset option to clear entered details.

Project Structure


House_Price_Prediction/
│
├── app.py
├── model.pkl
├── templates/
│   └── index.html
├── static/
├── requirements.txt
└── README.md


Installation and Execution

Step 1: Clone the repository**

git clone YOUR_GITHUB_REPOSITORY_LINK


Step 2: Open the project folder**

cd House_Price_Prediction


Step 3: Install the required packages**

pip install -r requirements.txt


Step 4: Run the Flask application**


python app.py


Step 5: Open the application**

Open your browser and visit:

http://127.0.0.1:5000

 Input Features

| Feature | Description |
|---|---|
| Area | House area in square feet |
| Bedrooms | Number of bedrooms |
| Location Rating | Location quality rating from 1 to 5 |

Working
1. The user enters the property details.
2. The Flask application receives the input.
3. The trained Linear Regression model processes the input.
4. The application displays the estimated house price.

Conclusion
This project demonstrates how Machine Learning can be integrated with web development to build a practical house price prediction application. It provides experience in data analysis, model development, prediction, and Flask-based deployment.
Developed as a Machine Learning and Data Science project.
