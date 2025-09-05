import pickle
import os
from sklearn.linear_model import LogisticRegression

# Dummy training data (replace with your real dataset)
X = [[0], [1], [2], [3]]
y = [0, 0, 1, 1]

# Train the model
model = LogisticRegression()
model.fit(X, y)

# Ensure the models directory exists
os.makedirs("models", exist_ok=True)

# Save the model correctly
with open("models/glof_model.pkl", "wb") as f:
    pickle.dump(model, f)

print("✅ Model trained and saved to models/glof_model.pkl")
