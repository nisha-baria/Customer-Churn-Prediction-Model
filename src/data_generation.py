import pandas as pd
import numpy as np

def generate_data(n=1000):
    np.random.seed(42)
    data = {
        'customer_id': range(1, n+1),
        'tenure': np.random.randint(1, 72, n),
        'monthly_charges': np.random.uniform(20, 120, n),
        'total_charges': np.random.uniform(100, 5000, n),
        'support_tickets': np.random.randint(0, 10, n),
        'is_active': np.random.choice([0, 1], n),
        'churn': np.random.choice([0, 1], n, p=[0.7, 0.3]) # 30% churn rate
    }
    df = pd.DataFrame(data)
    df.to_csv('customer_data.csv', index=False)
    print("Dataset 'customer_data.csv' created!")

if __name__ == "__main__":
    generate_data()