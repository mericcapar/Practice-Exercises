import pandas as pd
import numpy as np

price_list = [4.75,4.25,5.25]
prices = pd.Series(price_list)
print(prices)
prices = pd.Series(price_list, index = ['Latte','Cold Brew','Mocha'])
print(prices)
menu_dict = {'Chai':4.50, 'Espresso':3.00}
more_prices = pd.Series(menu_dict)
print(more_prices)
print(prices['Mocha'])

# Task 1.2 Build the stock dataframe
stock_data = {
    'drinks': ['Latte','Cold Brew','Mocha'],
    'cups_left' : [120,54,98]
    }
stock = pd.DataFrame(stock_data)
print(stock)
print(stock.to_string())
arr = np.array([[120,54,98]])
print(pd.DataFrame(arr))

# Task 1.3: Insert a column and build sample data
stock.insert(1, 'size', ['M', 'L', 'M'])
print(stock)
sample = pd.DataFrame(np.arange(6).reshape((3, 2)),
                      index=['Back Bay', 'Kendall', 'Seaport'],
                      columns=['Mon', 'Tue'])
print(sample)

# Task 1.4 Rows by label and by position
cups = pd.DataFrame({'Mon':[120,98,143],'Tue':[135,110,128]},
                    index = ['Back Bay','Kendall','Seaport'])

print(cups)
print(cups['Kendall':])
print(cups.loc['Seaport'])
print(cups.loc[['Back Bay','Seaport']])
print(cups.iloc[0])
#print(cups.loc[0]) #Key Error