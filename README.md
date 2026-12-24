# Machine Learning Project

This project compares machine-learning models for predicting ride-surge factors.

## Project folders

- `notebooks/` - model training and evaluation notebooks
- `preprocessing/` - data preprocessing notebook
- `gui/` - simple GUI for viewing and comparing model results

## Run the GUI

Open PowerShell in the project folder and run:

```powershell
python gui/model_results_gui.py
```

The GUI displays MAE, RMSE, R², and accuracy within ±0.25% for the selected models. You can select multiple models to compare them, or use **Best Model** to select the model with the lowest testing RMSE.

Linear SVR is included but currently shows `Not run` because its notebook has not been executed.
