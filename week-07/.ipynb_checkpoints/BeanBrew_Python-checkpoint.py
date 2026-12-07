# Bean & Brew - Week 7, Module 1
import numpy as np


# Task 1.1: Loop through a 2D array
# rows: Back Bay, Kendall Square | columns: Mon, Tue, Wed
cups = np.array([[120, 135, 150],
 [98, 110, 104]])

for row in cups: 
    print(row)
for row in cups:
    for value in row:
        print(value)

# Task 1.2: Join and stack the store data
seaport = np.array([[143, 128, 161]])
all_stores = np.concatenate((cups, seaport)) # axis=0: add a row
print(all_stores)

thu_fri = np.array([[140, 172], [101, 95], [150, 166]])
week = np.concatenate((all_stores, thu_fri), axis=1) # add columns
print(week)

mon = np.array([120, 98, 143])
tue = np.array([135, 110, 128])
print(np.hstack((mon, tue)))
print(np.vstack((mon, tue)))
print(np.stack((mon, tue), axis=1))
