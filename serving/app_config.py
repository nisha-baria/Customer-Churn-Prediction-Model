# API Configuration
HOST = "127.0.0.1"
PORT = 8001
MODEL_NAME = "Customer Churn Prediction"
VERSION = "1.0.0"

def get_server_info():
    return f"{MODEL_NAME} is running on v{VERSION}"