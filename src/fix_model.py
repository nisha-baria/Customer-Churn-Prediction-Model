import joblib
import os
from xgboost import XGBClassifier
import numpy as np

if not os.path.exists('models'):
    os.makedirs('models')

X = np.random.rand(100, 5) 
y = np.random.randint(0, 2, 100)

model = XGBClassifier()
model.fit(X, y)

joblib.dump(model, "models/churn_calibrated.joblib")