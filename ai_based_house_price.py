# -*- coding: utf-8 -*-
"""
Created on Sat Jan 24 20:02:50 2026

@author: USER
"""

# AI-Based House Price Prediction System

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.datasets import fetch_california_housing
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.preprocessing import StandardScaler
import joblib

housing = fetch_california_housing()
X = housing.data
y = housing.target

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)
scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)
model = RandomForestRegressor(n_estimators=100, random_state=42)
model.fit(X_train, y_train)
joblib.dump(model, "rf_model.pkl")
joblib.dump(scaler, "scaler.pkl")
print("AI model is ready ✅")
y_pred = model.predict(X_test)
from sklearn.metrics import mean_squared_error, r2_score
mse = mean_squared_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)
print("Mean Squared Error:", mse)
print("R2 Score:", r2)
plt.scatter(y_test, y_pred)
plt.xlabel("Actual Price")
plt.ylabel("Predicted Price")
plt.title("AI Predicted vs Actual")
plt.show()
print("\n--- Enter House Details ---")
income = float(input("Income: "))
houseage = float(input("House Age: "))
number_of_rooms = int(input("Number Rooms: "))
number_of_bed = int(input("Number of Bedrooms: "))
population = float(input("Population: "))
aveocc = float(input("Average Occupancy: "))
latitude = float(input("Latitude: "))
longitude = float(input("Longitude: "))

user_data = np.array([[income,houseage,number_of_rooms,number_of_bed,
                       population, aveocc, latitude, longitude]])
user_data = scaler.transform(user_data)
usd_price = model.predict(user_data)[0] * 100000
inr_price=usd_price * 83

print("Predicted Price: ₹", round(inr_price,2))