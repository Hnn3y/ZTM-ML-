import pandas as pd

#One of the first things you'll want to do after you import some data into a pandas DataFrame is to start exploring it.

#pandas has many built in functions which allow you to quickly get information about a DataFrame.

car_sales = pd.read_csv("https://raw.githubusercontent.com/mrdbourke/zero-to-mastery-ml/master/data/car-sales.csv")
print(f"{car_sales}")

#.dtypes shows us what datatype each column contains.
print(f"{car_sales.dtypes}")

# .describe() gives you a quick statistical overview of the numerical columns.
print(f"{car_sales.describe()}")

# .info() shows a handful of useful information about a DataFrame such as:

#- How many entries (rows) there are
#- Whether there are missing values (if a columns non-null value is less than the number of entries, it has missing values)
#- The datatypes of each column
print(f"{car_sales.info()}")