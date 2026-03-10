import pandas as pd

dt = pd.read_csv("ventas_rentabilidad_ejercicio.csv")

print(dt.describe())
print(dt.info())
print(dt.head(10))