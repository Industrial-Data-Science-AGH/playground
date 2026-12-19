import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import sklearn
df = pd.read_csv("ames_data.csv")
df.columns = [col.replace(".", "") for col in df.columns]
df = df.loc[~df["Neighborhood"].isin(["GrnHill", "Landmrk"]), :]
df=df.loc[df["GrLivArea"]<=4000]c:\\Users\\aniak\\OneDrive\\Dokumenty\\IDS\\lab1\\zad1.py$0
ax = df.plot.scatter(
    x="GrLivArea", y="SalePrice", alpha=0.75, title="House area vs price"
)
plt.show()
def plot_distribution(values: pd.Series, title: str, bins: int = 50) -> None:
  values.plot.hist(bins=bins)
  plt.title(title)
  plt.ylabel("Liczba wystąpień")
  plt.xlabel("Wartość")
  plt.axvline(values.mean(), color="black", linestyle="--", label=f"Średnia={values.mean():.2f}")
  plt.axvline(values.median(), color="red", linestyle="--",label=f"Mediana={values.median():.2f}")
  plt.legend()
  plt.show()
  pass
plot_distribution(df["SalePrice"], "Ile sprzedano różnych budynków o konkretnych cenach")
y=np.log1p(df["SalePrice"])
df.pop("SalePrice")
plot_distribution(y, "SalePrice w skali logarytmicznej")
assert df["GrLivArea"].max() <= 4000
assert len(df) == 2922
assert "SalePrice" not in df.columns
assert len(y) == len(df)
assert 11 < y.mean() < 13

print("Solution is correct!")