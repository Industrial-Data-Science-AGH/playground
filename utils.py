import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

def plot_distribution(values: pd.Series, title: str, bins: int = 50, log: bool = False) -> None:
    mean = values.mean()
    median = values.median()

    plt.figure(figsize=(10, 6))

    plt.hist(
        values.dropna(),
        bins=bins,
        edgecolor="black",
        alpha=0.7,
        label="Distribution",
    )

    plt.axvline(
        mean,
        color="red",
        linestyle="--",
        linewidth=2,
        label=f"Mean: {mean:.2f}",
    )
    plt.axvline(
        median,
        color="green",
        linestyle="--",
        linewidth=2,
        label=f"Median: {median:.2f}",
    )

    plt.title(title)
    plt.xlabel(values.name)
    plt.ylabel("Quantity")

    if log:
        plt.xscale("symlog", linthresh=10000) # linthresh to strefa liniowa wok�? zera

    plt.legend()
    plt.grid(True, linestyle=":", alpha=0.6)

    plt.show()

from sklearn.metrics import mean_absolute_error, root_mean_squared_error

def evaluate_model(model, X_train, X_test, y_train, y_test) -> dict[str, float]:

    y_pred_train = model.predict(X_train)
    y_pred_test = model.predict(X_test)

    y_train_np = np.array(y_train)
    y_test_np = np.array(y_test)

    y_train_exp = np.expm1(y_train_np)
    y_test_exp = np.expm1(y_test_np)
    y_pred_train_exp = np.expm1(y_pred_train)
    y_pred_test_exp = np.expm1(y_pred_test)

    train_rmse = root_mean_squared_error(y_train_exp, y_pred_train_exp)
    train_mae = mean_absolute_error(y_train_exp, y_pred_train_exp)
    test_rmse = root_mean_squared_error(y_test_exp, y_pred_test_exp)
    test_mae = mean_absolute_error(y_test_exp, y_pred_test_exp)

    return {
        "train_rmse": round(train_rmse, 2),
        "test_rmse": round(test_rmse, 2),
        "train_mae": round(train_mae, 2),
        "test_mae": round(test_mae, 2)
    }