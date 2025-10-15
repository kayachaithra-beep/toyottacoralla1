import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
toy = pd.read_csv("ToyotaCorolla.csv", encoding='latin2')
print("Column names in the dataset:")
print(toy.columns)
toyo = toy[["Price", "Age_08_04", "KM", "HP", "cc", "Doors", "Gears", "Quarterly_Tax", "Weight"]]
toyo1 = toyo.rename(columns={
    "Age_08_04": "Age",
    "cc": "CC",
    "Quarterly_Tax": "QT"
})
print(toyo1.head())  
print(toy.head())
print(toyo.head())
print(toyo1.duplicated())
toyo2 = toyo1.drop_duplicates().reset_index(drop=True)
print(toyo2)
print(toyo2.corr())
print(toyo2.head())
print(toyo2.describe()
      
        )