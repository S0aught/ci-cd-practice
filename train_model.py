from pathlib import Path

import joblib
import pandas as pd
from sklearn.linear_model import LinearRegression


ROOT = Path(__file__).resolve().parent
DATA_PATH = ROOT / "training_data.csv"
MODEL_PATH = ROOT / "linear_model.pkl"
SUMMARY_PATH = ROOT / "linear_model.txt"


def main() -> None:
    data = pd.read_csv(DATA_PATH)
    x = data.iloc[:, :-1]
    y = data.iloc[:, -1]

    model = LinearRegression()
    model.fit(x, y)

    joblib.dump(model, MODEL_PATH)

    coefficient_text = ", ".join(f"{coef:.10f}" for coef in model.coef_)
    SUMMARY_PATH.write_text(
        f"Coefficients: [{coefficient_text}]\n"
        f"Intercept: {model.intercept_:.10f}\n",
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
