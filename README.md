# Insurance Claim Cost Prediction

A Streamlit regression prototype that estimates insurance claim charges from five user-entered variables. The notebook explores a tabular insurance dataset, fits regression models, evaluates a Gradient Boosting Regressor, and serializes the fitted model for the app.

## Project files

- `insurance_data.ipynb` — exploratory analysis, preprocessing, model training, evaluation, and model serialization.
- `insurance_app.py` — Streamlit prediction interface.
- `dataset/new_insurance_data.csv` — expected notebook input path. This dataset is not included in the current repository snapshot.
- `Insurance_Model.pkl` — generated model artifact. It is not included in the current repository snapshot.

## Local setup

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
```

To reproduce the model, place the permitted source dataset at `dataset/new_insurance_data.csv`, run the notebook from top to bottom, and confirm that the final training cells create `Insurance_Model.pkl` in the repository root. Then run:

```bash
streamlit run insurance_app.py
```

The app now reports a clear setup error if the model artifact is missing or cannot be loaded.

## Method

The notebook evaluates Linear Regression and Gradient Boosting Regression. The final serialization cell saves the Gradient Boosting model. The app accepts the five feature values in the order expected by the training notebook and displays a predicted charge in INR.

## Limitations

- The source dataset and trained model artifact are not committed, so the full workflow cannot currently be reproduced from this repository alone.
- Confirm the notebook's final feature names and order against the app's five inputs before relying on predictions.
- The notebook's outlier filtering and feature selection should be reviewed for data leakage and reproducibility; no independent validation is claimed here.
- Predictions are estimates from a project model, not insurer quotes, underwriting decisions, or financial advice.
- Do not load pickle files from untrusted sources.

## Technology

Python, Pandas, NumPy, Scikit-learn, Matplotlib, Seaborn, Statsmodels, Streamlit, and Pickle.

## Author

Janisha S · [GitHub](https://github.com/Janisha2005) · [LinkedIn](https://www.linkedin.com/in/s-janisha) · [Portfolio](https://janisha2005.github.io/Janisha-S-Portfolio/)
