import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import sklearn
df = pd.read_csv("ames_data.csv")
df.columns = [col.replace(".", "") for col in df.columns]
n_samples, n_features=df.shape
n_features-=1
numerical=df.select_dtypes(include="number")
categorical=df.select_dtypes(exclude="number")
trash, n_numerical=numerical.shape
trash,n_categorical=categorical.shape
n_numerical-=1
missing_pct=df.isna().mean()*100
missing_pct = missing_pct[missing_pct > 0].sort_values(ascending=False)
missing_pct.plot.bar()
plt.title('Procent brakujących wartości w poszczególnych kolumnach')
plt.xlabel('Kategorie')
plt.ylabel('Procent brakujacych wartości')
plt.show()

assert n_samples == 2930
assert n_features == 81
assert n_numerical == 38
assert n_categorical == 43

assert len(missing_pct) == 27
assert missing_pct.is_monotonic_decreasing
assert 99 < missing_pct["PoolQC"] < 100

print("Solution is correct!")