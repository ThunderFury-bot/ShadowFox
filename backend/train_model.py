import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression

# Load dataset
df = pd.read_csv("dataset/housing.csv")

# Fill missing values
df.fillna(df.mean(), inplace=True)

# Features and target
X = df.drop("MEDV", axis=1)
y = df["MEDV"]

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# Train model
model = LinearRegression()

model.fit(X_train, y_train)

# Save model
joblib.dump(model, "model.pkl")

print("Model Saved Successfully")