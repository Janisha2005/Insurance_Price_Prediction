from pathlib import Path

import numpy as np
import streamlit as st
import pickle

BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "Insurance_Model.pkl"


@st.cache_resource
def load_model():
    if not MODEL_PATH.is_file():
        st.error(
            "The trained model file 'Insurance_Model.pkl' is missing. "
            "Run the training notebook after providing its required dataset, "
            "then place the generated model beside insurance_app.py."
        )
        st.stop()
    try:
        with MODEL_PATH.open('rb') as model_file:
            return pickle.load(model_file)
    except Exception as exc:
        st.error(
            f"Unable to load the model ({type(exc).__name__}). "
            "Check that the artifact is valid and compatible with the installed scikit-learn version."
        )
        st.stop()


st.title("Insurance Claim Cost Prediction")
st.caption("Educational model estimate only — not an insurance quote or underwriting decision.")

model = load_model()

st.subheader("Input details")
children = st.number_input("Number of Children", min_value=0, max_value=20, value=1)
claim_amount = st.number_input("Previous Claim Amount", min_value=0.0, value=1000.0, step=100.0)
past_consultations = st.number_input("Number of Past Consultations", min_value=0, max_value=100, value=5)
hospital_expenditure = st.number_input("Hospital Expenditure", min_value=0.0, value=2000.0, step=100.0)
annual_salary = st.number_input("Annual Salary", min_value=0.0, value=50000.0, step=1000.0)

if st.button("Predict Insurance Cost"):
    input_data = np.asarray(
        [[children, claim_amount, past_consultations, hospital_expenditure, annual_salary]],
        dtype=float,
    )
    try:
        prediction = float(model.predict(input_data)[0])
    except Exception as exc:
        st.error(
            f"Prediction failed ({type(exc).__name__}). "
            "Verify that the model was trained with the same five features and their exact order."
        )
    else:
        if not np.isfinite(prediction):
            st.error("The model returned a non-finite value. Check the trained model.")
        else:
            st.metric("Predicted Insurance Cost", f"{prediction:,.2f}")
            st.caption("The value's currency and interpretation must be confirmed against the training dataset.")
