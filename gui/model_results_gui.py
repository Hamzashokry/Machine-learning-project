import tkinter as tk
from tkinter import ttk


# Values copied from the executed notebook outputs.
# Accuracy values are copied from each notebook's reported accuracy metric.
MODEL_RESULTS = {
    "Linear Regression": {
        "MAE": (0.0690, 0.1068),
        "RMSE": (0.1691, 0.1840),
        "R2": (0.6382, 0.7081),
        "Accuracy": (91.61, 86.92),
    },
    "Lasso": {
        "MAE": (0.0677, 0.1064),
        "RMSE": (0.1701, 0.1845),
        "R2": (0.6336, 0.7063),
        "Accuracy": (91.53, 86.88),
    },
    # Latest executed "After tuning" result from notebooks/03_linear-svr.ipynb.
    # This notebook reports accuracy within +/-0.10.
    "Linear SVR": {
        "MAE": (0.1579, 0.2274),
        "RMSE": (0.4009, 0.4395),
        "R2": (0.0152, -0.1587),
        "Accuracy": (84.9931, 64.7811),
    },
    "Decision Tree": {
        "MAE": (0.0529, 0.1164),
        "RMSE": (0.1429, 0.2196),
        "R2": (0.7414, 0.5842),
        "Accuracy": (93.86, 84.89),
    },
    "Random Forest": {
        "MAE": (0.0640, 0.1126),
        "RMSE": (0.1521, 0.1881),
        "R2": (0.7070, 0.6950),
        "Accuracy": (92.62, 86.27),
    },
    "Two-Stage Random Forest": {
        "MAE": (0.0415, 0.0929),
        "RMSE": (0.1740, 0.2169),
        "R2": (0.6168, 0.5944),
        "Accuracy": (95.58, 90.43),
    },
    "LightGBM": {
        "MAE": (0.0554, 0.1010),
        "RMSE": (0.1449, 0.1795),
        "R2": (0.7341, 0.7221),
        "Accuracy": (93.34, 87.31),
    },
}

BEST_MODEL = "LightGBM"  # Lowest available testing RMSE: 0.1795


class ResultsGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Model Results")
        self.root.geometry("900x300")
        self.root.minsize(650, 220)
        self.root.resizable(True, True)

        self.selected = {name: tk.BooleanVar(value=False) for name in MODEL_RESULTS}

        buttons = ttk.Frame(root, padding=(10, 10, 10, 4))
        buttons.pack(fill="x")
        for name, variable in self.selected.items():
            ttk.Checkbutton(
                buttons,
                text=name,
                variable=variable,
                command=self.refresh,
            ).pack(side="left", padx=3)
        ttk.Button(
            buttons,
            text="Best Model",
            command=self.select_best,
        ).pack(side="left", padx=(12, 3))

        self.table = ttk.Treeview(
            root,
            columns=("model", "mae", "rmse", "r2", "accuracy"),
            show="headings",
            height=8,
        )
        headings = {
            "model": "Model",
            "mae": "MAE (Train / Test)",
            "rmse": "RMSE (Train / Test)",
            "r2": "R² (Train / Test)",
            "accuracy": "Accuracy % (Train / Test)",
        }
        widths = {"model": 190, "mae": 145, "rmse": 145, "r2": 135, "accuracy": 210}
        for column, heading in headings.items():
            self.table.heading(column, text=heading)
            self.table.column(column, width=widths[column], anchor="center")
        self.table.pack(fill="both", expand=True, padx=10, pady=(0, 10))
        for column in headings:
            self.table.column(column, stretch=True)
        self.refresh()

    def select_best(self):
        for name, variable in self.selected.items():
            variable.set(name == BEST_MODEL)
        self.refresh()

    def refresh(self):
        for row in self.table.get_children():
            self.table.delete(row)

        selected_names = [
            name for name, variable in self.selected.items() if variable.get()
        ]

        # Best to worst: lowest testing RMSE first.
        selected_names.sort(
            key=lambda name: (
                MODEL_RESULTS[name] is None,
                MODEL_RESULTS[name]["RMSE"][1] if MODEL_RESULTS[name] else float("inf"),
            )
        )

        for name in selected_names:
            result = MODEL_RESULTS[name]
            values = (
                name,
                f"{result['MAE'][0]:.4f} / {result['MAE'][1]:.4f}",
                f"{result['RMSE'][0]:.4f} / {result['RMSE'][1]:.4f}",
                f"{result['R2'][0]:.4f} / {result['R2'][1]:.4f}",
                f"{result['Accuracy'][0]:.2f} / {result['Accuracy'][1]:.2f}",
            )
            self.table.insert("", "end", values=values)


if __name__ == "__main__":
    app = tk.Tk()
    ResultsGUI(app)
    app.mainloop()
