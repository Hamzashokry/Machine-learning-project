# Machine Learning Project

This project predicts ride-surge factors and compares the performance of several regression models.

## Models

The notebooks evaluate:

- Linear Regression
- Lasso Regression
- Linear SVR
- Decision Tree
- Random Forest
- Two-Stage Random Forest
- LightGBM

The GUI displays the stored notebook results for MAE, RMSE, R², and accuracy for both the training and testing sets. Selecting multiple models sorts them from best to worst by testing RMSE.

## Repository structure

```text
Machine-learning-project/
├── gui/
│   └── model_results_gui.py
├── notebooks/
│   ├── 01_linear_regression.ipynb
│   ├── 02-lasso.ipynb
│   ├── 03_linear-svr.ipynb
│   ├── 04_decision_tree.ipynb
│   └── 05_random_forest.ipynb
└── preprocessing/
    └── preprocessing (1).ipynb
```

## Run the GUI

From the project root, run:

```powershell
python gui/model_results_gui.py
```

The interface has one selectable button for each model, a **Best Model** button, and a resizable comparison table. The **Best Model** button selects the model with the lowest available testing RMSE.

## Accuracy note

The accuracy column uses the accuracy definition reported by each notebook. Most notebooks report the percentage of predictions within ±0.25 of the true surge factor. `03_linear-svr.ipynb` reports the percentage within ±0.10, so its accuracy should be interpreted using that notebook-specific definition.
