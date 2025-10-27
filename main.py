from fastapi import FastAPI
import numpy as np
from sklearn.linear_model import LinearRegression

app = FastAPI()
@app.get("/")

def home():
    return {"message " : "Hello ai ar!"}


@app.get("/ping")
def ping():
    return {"status": "alive!"}

@app.get("/predict") 
def train_model():
    # Generate some dummy data
    X = np.array([[1], [2], [3], [4], [5]])
    y = np.array([2, 3, 5, 7, 11])
    
    # Train a simple linear regression model
    model = LinearRegression()
    model.fit(X, y)
    
    # Make a prediction
    prediction = model.predict(([[9]]))[0]
    
    return {"predict" : float(prediction)}