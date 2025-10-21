import pickle
from sklearn.datasets import load_iris
from sklearn.ensemble import RandomForestClassifier
import os

# Load data
iris = load_iris()
X, y = iris.data, iris.target

# Train model
clf = RandomForestClassifier(n_estimators=100, random_state=42)
clf.fit(X, y)

# Ensure model directory exists
os.makedirs('model', exist_ok=True)

# Save model
with open('model/iris_model.pkl', 'wb') as f:
    pickle.dump(clf, f)
print("Model trained and saved as model/iris_model.pkl")