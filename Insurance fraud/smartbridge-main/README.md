# ClaimGuard AI: Insurance Fraud Detection System 🛡️

ClaimGuard AI is a high-performance, machine learning-powered application designed to detect fraudulent insurance claims with precision. By leveraging a **Random Forest Classifier** and automated feature engineering, the system provides real-time risk assessments for auto insurance providers.

## ✨ Key Features
- **Real-time Prediction**: Instant analysis of insurance claims to identify potential fraud.
- **Advanced ML Backend**: Utilizes a sophisticated Random Forest model trained on complex driver and vehicle data.
- **Date Feature Engineering**: Automated conversion of `Policy Bind Date` and `Incident Date` into four distinct features (Year/Month) for higher sensitivity.
- **Premium UI/UX**: A state-of-the-art dark-themed interface built for professional use.
- **Intelligent Preprocessing**: Automated encoding of 17+ categorical variables and standardized scaling across 38 features.

## 🚀 Technology Stack
- **Backend**: Python, Flask
- **Machine Learning**: Scikit-Learn (Random Forest), Joblib, NumPy, Pandas
- **Frontend**: HTML5, Vanilla CSS3 (Custom Design), JavaScript

## 📂 Project Structure
```text
ClaimGuard-AI/
├── app.py             # Main Flask application & 38-feature prediction pipeline
├── models/            
│   ├── new models/    # Latest model artifacts (Random Forest, Scaler, Encoders)
│   └── insuranceFraudDetection.ipynb  # Training and data analysis notebook
├── static/            # Frontend assets (CSS, JS, Images)
├── templates/         # HTML pages (Index, Predict)
├── requirements.txt   # Project dependencies (Flask, Pandas, Sklearn)
└── venv/              # Local virtual environment
```

## 🛠️ Installation & Setup

1. **Clone the repository:**
   ```bash
   git clone https://github.com/srushtiahire24-sudo/smartbridge.git
   cd smartbridge
   ```

2. **Create and activate a virtual environment:**
   ```bash
   python -m venv venv
   # On Windows:
   .\venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application:**
   ```bash
   python app.py
   ```
   *Access the app at `http://127.0.0.1:5000`*

## 🧪 Testing Case
Use this profile to verify the model's performance on a known fraudulent case:

| Feature | **Value** |
| :--- | :--- |
| **Months as Customer** | 328 |
| **Age** | 48 |
| **Policy Bind Date** | 2014-10-17 |
| **Incident Date** | 2015-01-25 |
| **Total Claim Amount** | $71,610 |
| **Incident Severity** | Major Damage |
| **Authorities Contacted** | Police |

Expected Result: **Fraudulent Claim Reported**

## ⚖️ License
Distributed under the MIT License.

---
**Developed for Advanced Insurance Analytics**
