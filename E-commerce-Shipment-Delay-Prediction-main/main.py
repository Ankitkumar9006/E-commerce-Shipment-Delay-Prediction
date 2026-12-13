from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.requests import Request
from fastapi.responses import HTMLResponse
import joblib
import pandas as pd
from fastapi.templating import Jinja2Templates
from fastapi.requests import Request
from fastapi.responses import HTMLResponse
app = FastAPI()
templates = Jinja2Templates(directory="templates")
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")
# Load model and encoders
model = joblib.load("model.pkl")
encoders = joblib.load("encoders.pkl")
print(encoders["Warehouse_block"].classes_)
print(encoders["Mode_of_Shipment"].classes_)
print(encoders["Product_importance"].classes_)
print(encoders["Gender"].classes_)

# Input schema
class DeliveryInput(BaseModel):
    Warehouse_block: str
    Mode_of_Shipment: str
    Customer_care_calls: int
    Customer_rating: int
    Cost_of_the_Product: int
    Prior_purchases: int
    Product_importance: str
    Gender: str
    Discount_offered: int
    Weight_in_gms: int


@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={}
)

@app.post("/predict")
def predict(data: DeliveryInput):

    warehouse_map = {
        "A": 0,
        "B": 1,
        "C": 2,
        "D": 3,
        "F": 4
    }

    shipment_map = {
        "Flight": 0,
        "Road": 1,
        "Ship": 2
    }

    importance_map = {
        "high": 0,
        "low": 1,
        "medium": 2
    }

    gender_map = {
        "F": 0,
        "M": 1
    }

    input_data = {
        "Warehouse_block": warehouse_map[data.Warehouse_block],
        "Mode_of_Shipment": shipment_map[data.Mode_of_Shipment],
        "Customer_care_calls": data.Customer_care_calls,
        "Customer_rating": data.Customer_rating,
        "Cost_of_the_Product": data.Cost_of_the_Product,
        "Prior_purchases": data.Prior_purchases,
        "Product_importance": importance_map[data.Product_importance],
        "Gender": gender_map[data.Gender],
        "Discount_offered": data.Discount_offered,
        "Weight_in_gms": data.Weight_in_gms
    }

    df = pd.DataFrame([input_data])

    prediction = model.predict(df)[0]

    result = "Delayed" if prediction == 1 else "On Time"

    return {
        "prediction": result
    }