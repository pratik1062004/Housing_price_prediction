import pandas as pd
from sklearn.linear_model import LinearRegression
import joblib

# Create the dataset
data = {
    "Area": [800, 1000, 1200, 1500, 1800, 2000, 900, 1300, 1600, 2200],
    "Bedrooms": [1, 2, 2, 3, 3, 4, 2, 3, 3, 4],
    "LocationRating": [2, 3, 4, 4, 5, 5, 2, 3, 4, 5],
    "Price": [3500000, 5000000, 6500000, 8500000, 10500000,
              12500000, 4200000, 7000000, 9000000, 14000000]
}

df = pd.DataFrame(data)

# Features and target
X = df[["Area", "Bedrooms", "LocationRating"]]
y = df["Price"]

# Train Linear Regression model
model = LinearRegression()
model.fit(X, y)

# Save trained model
joblib.dump(model, "house_price_model.pkl")

print("house_price_model.pkl created successfully!")
