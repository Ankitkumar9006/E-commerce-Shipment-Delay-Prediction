# E-Commerce Shipment Delay Prediction

## Overview

This project predicts whether an e-commerce shipment will be delivered on time or delayed using Machine Learning. The application is built with **XGBoost**, served through **FastAPI**, containerized with **Docker**, and designed for deployment on cloud platforms such as Render.

## Live Demo

https://e-commerce-shipment-delay-prediction-u82x.onrender.com/

## Features

* Predict shipment delivery status (On Time / Delayed)
* Interactive web interface built with HTML, CSS, and JavaScript
* FastAPI REST API for real-time predictions
* Dockerized application for portable deployment
* End-to-end machine learning workflow

## Tech Stack

### Machine Learning

* Python
* Pandas
* NumPy
* Scikit-learn
* XGBoost

### Backend

* FastAPI
* Uvicorn

### Frontend

* HTML
* CSS
* JavaScript

### Deployment & DevOps

* Docker
* Git
* GitHub
* Render

---

## Project Architecture

User Input → Web UI → FastAPI API → XGBoost Model → Prediction Result

---

## Dataset Features

* Warehouse Block
* Mode of Shipment
* Customer Care Calls
* Customer Rating
* Cost of Product
* Prior Purchases
* Product Importance
* Gender
* Discount Offered
* Weight in Grams

### Target Variable

* 0 → Delivered On Time
* 1 → Shipment Delayed

---

## Machine Learning Workflow

1. Data Preprocessing
2. Categorical Encoding
3. Model Training
4. Model Evaluation
5. Model Serialization using Joblib
6. API Development with FastAPI
7. Docker Containerization
8. Deployment Preparation

---

## Model Used

### XGBoost Classifier

Why XGBoost?

* High predictive performance
* Handles feature interactions effectively
* Robust against overfitting
* Widely used in industry ML applications

---

## Local Setup

### Clone Repository

```bash
git clone <repository-url>
cd E-commerce-Shipment-Delay-Prediction
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run Application

```bash
uvicorn main:app --reload
```

Open:

```text
http://127.0.0.1:8000
```

---

## Docker Setup

### Build Docker Image

```bash
docker build -t delivery-predictor .
```

### Run Docker Container

```bash
docker run -p 10000:10000 delivery-predictor
```

Open:

```text
http://localhost:10000
```

---

## API Endpoint

### Predict Shipment Status

```http
POST /predict
```

Example Response:

```json
{
  "prediction": "Delayed"
}
```

---

## Future Improvements

* Model monitoring dashboard
* Batch prediction support
* CI/CD pipeline integration
* Cloud-native deployment
* Advanced feature engineering

---

## Key Skills Demonstrated

* Machine Learning Model Development
* Feature Engineering
* XGBoost
* FastAPI
* REST APIs
* Docker
* Git & GitHub
* Deployment Readiness

---
 
