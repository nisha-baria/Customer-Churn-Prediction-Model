import pandas as pd
from xgboost import XGBClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report
import joblib

# 1. Load Data
df = pd.read_csv('customer_data.csv')
X = df.drop(['customer_id', 'churn'], axis=1)
y = df['churn']

# 2. Split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 3. Train Model
model = XGBClassifier(n_estimators=100, learning_rate=0.1)
model.fit(X_train, y_train)

# 4. Evaluate
print(classification_report(y_test, model.predict(X_test)))

# 5. Save Model
joblib.dump(model, 'churn_model.pkl')
print("Model saved as 'churn_model.pkl'")