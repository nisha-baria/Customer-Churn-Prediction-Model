# 🚀 Customer Churn Prediction API

This project is a Machine Learning based application developed to predict customer churn. It uses an **XGBoost** model served through **FastAPI**.

## 🛠️ Tech Stack
* **Python** (Programming Language)
* **FastAPI** (API Framework)
* **XGBoost** (Machine Learning Model)
* **Uvicorn** (ASGI Server)
* **Joblib** (Model Serialization)

## 📂 Project Structure
```text
├── data/               # Dataset folder
├── model/              # Trained model file
├── notebooks/          # Analysis notebooks
├── main.py             # Main API Script
├── train.py            # Training Script
└── requirements.txt    # Dependencies

🚀 How to Run the Project

1. Install Dependencies:
pip install -r requirements.txt

2. Run the Server:
uvicorn apps.main:app --reload --port 8001

3. Test API:
Go to http://127.0.0.1:8001/docs in browser.

🤝 Acknowledgements
I would like to express my sincere gratitude to my mentor Umesh Yadav for his constant guidance, technical support, and encouragement throughout the development of this project.


