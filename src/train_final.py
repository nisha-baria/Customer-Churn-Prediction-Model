import joblib
import os
from xgboost import XGBClassifier
import numpy as np

# Folder check
if not os.path.exists('models'):
    os.makedirs('models')

# Dummy data training
X = np.random.rand(100, 5) 
y = np.random.randint(0, 2, 100)

model = XGBClassifier()
model.fit(X, y)

# File save 
joblib.dump(model, "models/churn_calibrated.joblib")