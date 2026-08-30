import pandas as pd

df = pd.read_csv("data/Crop_recommendation.csv", sep=";")

print(df.shape)
print(df.info())
print(df.isnull().sum())
print(df["label"].value_counts())
print(df.describe())