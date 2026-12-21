import pandas as pd

# Creating a series of car types
cars = pd.Series(["BMW", "Toyota", "Honda"])
print(f"{cars}")

# Creating a series of colours
colours = pd.Series(["Blue", "Red", "White"])
print(f"{colours}")

# You can create a DataFrame by using pd.DataFrame() and passing it a Python dictionary.

# Creating a DataFrame of cars and colours
car_data = pd.DataFrame({"Car type": cars, 
                         "Colour": colours})
print(f"{car_data}")

#Note: Make sure your two Series are the same size before combining them in a DataFrame.

# Exercises
#1. Make a Series of different foods.
food_series= pd.Series(["Rice, Beans, Yam"])
print(f"{food_series}")
#2. Make a Series of different dollar values (these can be integers).
dollar=(["$5, $10, $1000"])
print(f'{dollar}')
#3. Combine your Series's of foods and dollar values into a DataFrame
data = pd.DataFrame({'Foods': food_series,
                     'Currency': dollar})
print(f"{data}")

car_sales = pd.read_csv("https://raw.githubusercontent.com/mrdbourke/zero-to-mastery-ml/master/data/car-sales.csv")
print(f"{car_sales}")