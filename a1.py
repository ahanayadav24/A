# a1 Python AI Libraries and Iris Dataset Exploration
import numpy as np, pandas as pd, matplotlib.pyplot as plt, sklearn
from sklearn.datasets import load_iris
print("NumPy", np.__version__, "| Pandas", pd.__version__,
      "| Scikit-learn", sklearn.__version__)
df = load_iris(as_frame=True).frame
print(df.head())
print("Shape:", df.shape)
print(df.describe())
print("Missing values:\n", df.isnull().sum())
plt.scatter(df["sepal length (cm)"], df["petal length (cm)"],
            c=df["target"])
plt.xlabel("Sepal Length (cm)")
plt.ylabel("Petal Length (cm)")
plt.title("Iris Dataset Visualization")
plt.show()
