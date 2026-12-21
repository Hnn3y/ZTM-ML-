import pandas as pd
from pathlib import Path

car_sales = pd.read_csv("https://raw.githubusercontent.com/mrdbourke/zero-to-mastery-ml/master/data/car-sales.csv")
print(f"{car_sales}")

df = pd.read_csv("https://raw.githubusercontent.com/mrdbourke/zero-to-mastery-ml/master/data/car-sales.csv")
print(f"{df}")

# After you've made a few changes to your data, you might want to export it and save it so someone else can access the changes.
# pandas allows you to export DataFrame's to .csv format using .to_csv() or spreadsheet format using .to_excel().
car_sales.to_csv('https://raw.githubusercontent.com/mrdbourke/zero-to-mastery-ml/master/data/exported-car-sales.csv')

# Exercises
#1. Practice importing a .csv file using pd.read_csv(), you can download heart-disease.csv. 
# This file contains annonymous patient medical records and whether or not they have heart disease.
heart_csv = pd.read_csv(r"PANDAS\data\heart-disease.csv")
print(f"{heart_csv}")

heart_csv.to_csv(r"PANDAS\data\exported-heart-disease.csv", index=False)
heart_csv.to_excel(r"PANDAS\data\exported-heart-disease.xlsx", index=False)