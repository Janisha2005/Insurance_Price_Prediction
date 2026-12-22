# Insurance Cost Prediction

A Streamlit interface and exploratory modelling notebook for an insurance-cost prediction exercise. The notebook compares a Linear Regression model with a Gradient Boosting Regressor. The app is intended to load the trained Gradient Boosting model saved by the notebook.

## Repository contents

- `insurance_app.py` — Streamlit prediction interface.
- `insurance_data.ipynb` — exploratory analysis, data preparation, model training, and model serialization.
- `requirements.txt` — notebook and application dependencies.

## Important setup status

The notebook currently reads `dataset/new_insurance_data.csv`, but that dataset path is not present in the repository. The Streamlit app expects `Insurance_Model.pkl`, which is also not committed. Therefore, a fresh clone cannot currently run end-to-end.

To reproduce the project, obtain the original dataset through an authorised source, place it at `dataset/new_insurance_data.csv`, run the notebook from top to bottom, and confirm it generates `Insurance_Model.pkl` in the repository root. Do not upload private or restricted data.

## Run the app after training

```bash
python -m pip install -r requirements.txt
streamlit run insurance_app.py
```

The app now reports a clear message when the model file is missing or incompatible. Predictions are checked for finite output and are labelled as educational estimates.

## Model and data limitations

- Confirm feature definitions, ordering, units, and target currency against the source dataset before interpreting predictions.
- The notebook imputes missing values, filters outliers, and performs VIF-based feature selection before the train/test split. These operations use information from the eventual holdout set, creating preprocessing leakage. Rebuild the workflow so the split happens first and all learned preprocessing/feature-selection steps are fitted on training data only (preferably in a scikit-learn Pipeline). Until then, treat the reported holdout metrics as potentially optimistic.
- The app does not provide insurance quotes, underwriting recommendations, or financial advice.
- The serialized model must be generated from the same five input features in the same order as the app.

## Author

Janisha S · [GitHub](https://github.com/Janisha2005) · [LinkedIn](https://www.linkedin.com/in/s-janisha) · [Portfolio](https://janisha2005.github.io/Janisha-S-Portfolio/)
