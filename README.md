# Insurance Claim Cost Prediction

A regression project that explores prediction of insurance-related costs from customer and claim-history variables. The repository contains a Jupyter notebook for data analysis/model training and a Streamlit interface for entering feature values and requesting a prediction.

## Project objective

Demonstrate a supervised learning workflow for estimating a target insurance-cost value from a small set of structured inputs. This is an educational prototype; it is not an insurer-approved pricing or claims assessment tool.

## Application inputs

The current Streamlit application accepts:

| Input | App label / unit |
|---|---|
| Number of children | Count |
| Previous claim amount | US dollars ($) |
| Number of past consultations | Count |
| Hospital expenditure | US dollars ($) |
| Annual salary | Indian rupees (₹) |

The app displays the predicted output with a rupee symbol. However, the inputs mix USD and INR labels. The dataset's actual units and the target variable's currency must be confirmed from the source data and notebook before interpreting any prediction. The displayed currency symbol alone does not perform currency conversion.

## Repository files

- `insurance_data.ipynb` — data inspection, analysis, model training, and evaluation workflow.
- `insurance_app.py` — Streamlit prediction interface.
- `Insurance_Model.pkl` — model file expected by the application; it is not present in the current repository snapshot.

## Technology

- Python
- NumPy and Pandas
- Scikit-learn
- Streamlit
- Pickle model serialization
- Jupyter Notebook

## Run locally

1. Clone the repository.
2. Create and activate a Python virtual environment.
3. Install the packages required by the notebook and app, including `streamlit`, `numpy`, `pandas`, and `scikit-learn`.
4. Run the notebook to reproduce training and export a compatible model to `Insurance_Model.pkl`.
5. Start the interface:

```bash
streamlit run insurance_app.py
```

A fresh clone cannot currently run the prediction app because the expected model artifact is not committed. The model must be generated using the same feature order and preprocessing expected by the application.

## Model evaluation

Use the notebook's held-out evaluation results when reporting model performance. The evaluation should be checked for data leakage, particularly any outlier filtering or preprocessing performed before the train/test split. This README does not assert a performance metric that has not been independently reproduced from the current repository state.

## Limitations and responsible use

- The exact dataset provenance, target definition, and currency/unit conventions should be documented before interpreting predictions.
- The current input labels mix USD and INR; resolve this inconsistency before presenting the app as a reliable calculator.
- Predictions depend on the training data and must not be treated as actual insurance quotes, claim approvals, or underwriting decisions.
- The repository does not demonstrate production deployment, insurer integration, or validation on current insurance data.

## Author

Janisha S · [GitHub](https://github.com/Janisha2005) · [LinkedIn](https://www.linkedin.com/in/s-janisha) · [Portfolio](https://janisha2005.github.io/Janisha-S-Portfolio/)
