# Insurance Cost Prediction

A Streamlit machine-learning application that estimates insurance-related costs from user-provided inputs. The repository includes a data-analysis and model-training notebook, a Streamlit interface, and a serialized model file.

## Application inputs

The interface accepts insurance-related attributes including:

- Number of children
- Previous claim amount
- Number of consultations
- Hospital expenditure
- Annual salary

The exact meaning and units of each feature should be checked against the dataset and notebook before interpreting a prediction.

## Project files

- `insurance_app.py` — Streamlit application.
- `insurance_data.ipynb` — data analysis and model training notebook.
- `Insurance_Model.pkl` — trained model required by the application.

## Technology

- Python
- Pandas and NumPy
- Scikit-learn
- Streamlit
- Pickle for model serialization

## Run locally

1. Clone the repository.
2. Create and activate a virtual environment.
3. Install the project's dependencies. Add a `requirements.txt` if one is not already present.
4. Confirm `Insurance_Model.pkl` is available at the path expected by `insurance_app.py`.
5. Start the app:

```bash
streamlit run insurance_app.py
```

## Model evaluation and limitations

Review the notebook for the selected estimator, preprocessing, train/test split, and evaluation metrics. Do not use the predicted value as a real insurance quote or underwriting decision. Model performance depends on the source data, feature definitions, and validation method.

## Author

Janisha S · [GitHub](https://github.com/Janisha2005) · [LinkedIn](https://www.linkedin.com/in/s-janisha) · [Portfolio](https://janisha2005.github.io/Janisha-S-Portfolio/)
