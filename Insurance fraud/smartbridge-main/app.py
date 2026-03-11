"""
Smart Bridge — Auto Insurance Claims Fraud Detection
Flask Server Application
"""

from flask import Flask, render_template, request
import pandas as pd
import joblib
import pickle
import numpy as np
import os
import warnings
warnings.filterwarnings("ignore")

# ─────────────────────────────────────────
# Resolve paths
# ─────────────────────────────────────────
BASE_DIR    = os.path.dirname(os.path.abspath(__file__))
MODELS_DIR  = os.path.join(BASE_DIR, "models")

# ─────────────────────────────────────────
# Load updated model, scaler, and encoders
# ─────────────────────────────────────────
model_path   = os.path.join(MODELS_DIR, "new models", "random_forest.pkl")
scaler_path  = os.path.join(MODELS_DIR, "new models", "scaler.pkl")
encoders_path = os.path.join(MODELS_DIR, "new models", "encoders.pkl")

model    = joblib.load(model_path)
scaler   = joblib.load(scaler_path)
encoders = joblib.load(encoders_path)

# ─────────────────────────────────────────
# Flask application instance
# ─────────────────────────────────────────
app = Flask(__name__)


# ── Route: Home ───────────────────────────
@app.route("/")
def home():
    return render_template("index.html")


# ── Route: About ──────────────────────────
@app.route("/about")
def about():
    return render_template("index.html", section="about")


# ── Route: Predict form ───────────────────
@app.route("/predict", methods=["GET", "POST"])
def predict():
    result = None
    is_fraud = None
    error = None

    if request.method == "POST":
        try:
            # ── Step 1: Extract form values ──
            # Policy Dates
            policy_date_raw = request.form["policy_bind_date"]
            incident_date_raw = request.form["incident_date"]
            
            p_date = pd.to_datetime(policy_date_raw)
            i_date = pd.to_datetime(incident_date_raw)

            data = {
                'months_as_customer': int(request.form["months_as_customer"]),
                'age': int(request.form["age"]),
                'policy_state': request.form["policy_state"],
                'policy_csl': request.form["policy_csl"],
                'policy_deductable': int(request.form["policy_deductable"]),
                'policy_annual_premium': float(request.form["policy_annual_premium"]),
                'umbrella_limit': int(request.form["umbrella_limit"]),
                'insured_zip': int(request.form["insured_zip"]),
                'insured_sex': request.form["insured_sex"],
                'insured_education_level': request.form["education"],
                'insured_occupation': request.form["occupation"],
                'insured_hobbies': request.form["hobbies"],
                'insured_relationship': request.form["relationship"],
                'capital-gains': int(request.form["capital_gains"]),
                'capital-loss': int(request.form["capital_loss"]),
                'incident_type': request.form["incident_type"],
                'collision_type': request.form["collision_type"],
                'incident_severity': request.form["incident_severity"],
                'authorities_contacted': request.form["authorities"],
                'incident_state': request.form["incident_state"],
                'incident_city': request.form["incident_city"],
                'incident_hour_of_the_day': int(request.form["incident_hour"]),
                'number_of_vehicles_involved': int(request.form["num_vehicles"]),
                'property_damage': request.form["property_damage"],
                'bodily_injuries': int(request.form["bodily_injuries"]),
                'witnesses': int(request.form["witnesses"]),
                'police_report_available': request.form["police_report"],
                'total_claim_amount': float(request.form["total_amount"]),
                'injury_claim': float(request.form["injury_claim"]),
                'property_claim': float(request.form["property_claim"]),
                'vehicle_claim': float(request.form["vehicle_claim"]),
                'auto_make': request.form["auto_make"],
                'auto_model': request.form["auto_model"],
                'auto_year': int(request.form["auto_year"]),
                # Expanded Date Features
                'policy_year': p_date.year,
                'policy_month': p_date.month,
                'incident_year': i_date.year,
                'incident_month': i_date.month
            }

            # ── Step 2: Build the PRECISE 38-feature DataFrame (as confirmed by verify_feature_order) ──
            columns_order = [
                'months_as_customer', 'age', 'policy_state', 'policy_csl', 'policy_deductable', 
                'policy_annual_premium', 'umbrella_limit', 'insured_zip', 'insured_sex', 
                'insured_education_level', 'insured_occupation', 'insured_hobbies', 
                'insured_relationship', 'capital-gains', 'capital-loss', 'incident_type', 
                'collision_type', 'incident_severity', 'authorities_contacted', 
                'incident_state', 'incident_city', 'incident_hour_of_the_day', 
                'number_of_vehicles_involved', 'property_damage', 'bodily_injuries', 
                'witnesses', 'police_report_available', 'total_claim_amount', 
                'injury_claim', 'property_claim', 'vehicle_claim', 'auto_make', 
                'auto_model', 'auto_year', 'policy_year', 'policy_month', 
                'incident_year', 'incident_month'
            ]
            
            # Create list of values in exact order
            input_row = [[data[col] for col in columns_order]]
            df = pd.DataFrame(input_row, columns=columns_order)

            # ── Step 3: Encode categorical features using the saved LabelEncoders ──
            for col in df.columns:
                if col in encoders:
                    try:
                        df[col] = encoders[col].transform(df[col].astype(str))
                    except Exception as enc_err:
                        # Unseen categories fallback to index 0 or similar
                        df[col] = 0

            # ── Step 4: Scale features ──
            scaled_input = scaler.transform(df)

            # ── Step 5: Predict ──
            prediction = int(model.predict(scaled_input)[0])

            if prediction == 1:
                result   = "Fraudulent Claim Reported"
                is_fraud = True
            else:
                result   = "Legitimate Claim"
                is_fraud = False

        except Exception as e:
            error = f"Error processing prediction: {str(e)}"

    return render_template("predict.html", result=result, is_fraud=is_fraud, error=error)


# ─────────────────────────────────────────
# Main entry point
# ─────────────────────────────────────────
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True, use_reloader=False)
