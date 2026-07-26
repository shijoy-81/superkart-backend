import joblib
import pandas as pd
from flask import Flask, request, jsonify

# Initialize the Flask application
app = Flask("SuperKart Sales Prediction")

# Load the trained pipeline (preprocessing + model)
model = joblib.load("superkart_sales_prediction_model_v1_0.joblib")


@app.get("/")
def home():
    """Health-check endpoint."""
    return "Welcome to the SuperKart Sales Prediction API!"


@app.post("/v1/predict")
def predict():
    """Single prediction endpoint. Expects a JSON payload with product/store attributes."""
    payload = request.get_json()

    input_data = pd.DataFrame([{
        "Product_Weight": payload["Product_Weight"],
        "Product_Sugar_Content": payload["Product_Sugar_Content"],
        "Product_Allocated_Area": payload["Product_Allocated_Area"],
        "Product_MRP": payload["Product_MRP"],
        "Store_Size": payload["Store_Size"],
        "Store_Location_City_Type": payload["Store_Location_City_Type"],
        "Store_Type": payload["Store_Type"],
        "Product_Id_char": payload["Product_Id_char"],
        "Store_Age_Years": payload["Store_Age_Years"],
        "Product_Type_Category": payload["Product_Type_Category"],
    }])

    prediction = model.predict(input_data)[0]
    return jsonify({"Sales": round(float(prediction), 2)})


@app.post("/v1/batchpredict")
def batch_predict():
    """Batch prediction endpoint. Expects a CSV file with the same feature columns."""
    file = request.files["file"]
    batch_df = pd.read_csv(file)

    predictions = model.predict(batch_df)
    batch_df["Predicted_Sales"] = [round(float(p), 2) for p in predictions]

    return jsonify({"Predictions": batch_df["Predicted_Sales"].tolist()})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=7860)
