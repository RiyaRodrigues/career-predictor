import os
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import pickle

# Load dataset
data = pd.read_csv("dataset/career_data.csv")

X = data.drop("career", axis=1)
y = data["career"]

model = RandomForestClassifier()
model.fit(X, y)

# ✅ Create folder automatically if not exists
os.makedirs("model", exist_ok=True)

# Save model
pickle.dump(model, open("model/career_model.pkl", "wb"))

print("Model trained and saved successfully!")