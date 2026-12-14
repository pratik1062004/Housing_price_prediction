import pandas as pd
from sklearn.model_selection import train_test_split

# Load dataset
data = pd.read_csv("house_data.csv")

# Features and target
X = data[['Area', 'Bedrooms', 'LocationRating']]
y = data['Price']

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

print("Data preprocessing completed")
