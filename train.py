"""
train.py
Allena un classificatore sul dataset Iris e salva il modello su disco.
"""

from sklearn.datasets import load_iris
from sklearn.ensemble import RandomForestClassifier
import joblib

# Carica il dataset Iris (già incluso in scikit-learn)
iris = load_iris()
X, y = iris.data, iris.target

# Allena il classificatore
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X, y)

# Salva il modello addestrato su disco
joblib.dump(model, "model.joblib")

print("Modello addestrato e salvato in model.joblib")
