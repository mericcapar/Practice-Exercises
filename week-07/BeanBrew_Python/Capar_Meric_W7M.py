# Bean & Brew - Week 7, Module 1
# Meric Capar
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
all_stores = np.concatenate((cups, seaport))   # axis=0: add a row
print(all_stores)
thu_fri = np.array([[140, 172], [101, 95], [150, 166]])
week = np.concatenate((all_stores, thu_fri), axis=1)   # add columns
print(week)
mon = np.array([120, 98, 143])
tue = np.array([135, 110, 128])
print(np.hstack((mon, tue)))
print(np.vstack((mon, tue)))
print(np.stack((mon, tue), axis=1))

# Task 1.3: Predict, then run
seaport_week = np.array([143, 128, 161, np.nan, 166])
print(seaport_week)
print(seaport_week.dtype)
print(np.sum(seaport_week))
seaport_none = np.array([143, 128, 161, None, 166])
print(seaport_none.dtype)
# print(seaport_none + 1)   # broken: TypeError, None can't do maths
print(seaport_week + 1)

# Task 1.4: Split the week into parts
days = np.array([140, 152, 138, 160, 171, 199, 185])   # Mon to Sun
halves = np.array_split(days, 2)
print(halves)
print(halves[1])
by_store = np.array_split(week, 3)
print(by_store[2])   # Seaport

# Task 1.5: Find the slow days with where()
TARGET = 150
print(np.where(days < TARGET))
print(np.where(days < TARGET, 'below', 'met'))
print(np.where(days < TARGET, days + 15, days))   # promo boost

# Task 1.6: Sort and filter the sales
print(np.sort(days))
print(days)
codes = np.array(['95', '100', '9', '120'])
print(np.sort(codes))   # prediction: text sorts character by character, so '100' comes before '9'
print(np.sort(week))
busy = days > 160
print(busy)
print(days[busy])

# Task 2.1: Make repeatable random numbers
np.random.seed(7)
test_orders = np.random.randint(1, 6, size=(2, 5))
print(test_orders)
tips = np.random.rand(2, 3)
print(tips)

# Task 2.2: Predict, then run
np.random.seed(7)
sizes = ['small', 'medium', 'large']
# broken: ValueError, the probabilities add up to 1.1 instead of 1
# orders = np.random.choice(sizes, p=[0.3, 0.5, 0.3], size=10)
orders = np.random.choice(sizes, p=[0.2, 0.5, 0.3], size=10)
print(orders)
print(orders[orders == 'large'])
print(np.random.choice(sizes))

# Task 2.3: Simulate wait times with normal()
np.random.seed(7)
waits = np.random.normal(loc=4, scale=1, size=1000)
print(np.round(np.mean(waits), 2))
print(np.round(np.std(waits), 2))
within_1 = waits[np.absolute(waits - 4) < 1]
print(len(within_1))
within_2 = waits[np.absolute(waits - 4) < 2]
print(len(within_2))

# Task 3.1: Shuffle the barista rota
np.random.seed(7)
baristas = np.array(['Ana', 'Ben', 'Cho', 'Dev', 'Eli'])
print(np.random.permutation(baristas))
print(baristas)
np.random.shuffle(baristas)
print(baristas)

# Task 3.2: Revenue and cost with arithmetic ufuncs
mon_cups = np.array([120, 98, 143])
avg_price = np.array([4.50, 4.25, 4.75])
revenue = np.multiply(mon_cups, avg_price)
print(revenue)
cost = np.array([310, 260, 380])
print(np.subtract(revenue, cost))   # profit
print(np.divmod(mon_cups, 25))      # (sleeves, leftover cups)
print(np.absolute(np.array([-12, 5, -3])))

# Task 3.3: Predict, then run
changes = np.array([-2.7, -0.5, 0.5, 1.5, 2.5, 3.46])
print(np.trunc(changes))
# print(np.fix(changes))   # fix() is deprecated in newer NumPy; trunc() gives the same result
print(np.floor(changes))
print(np.ceil(changes))
print(np.round(changes))      # prediction: halfway values go to the nearest even number (0.5 -> 0, 1.5 -> 2, 2.5 -> 2)
print(np.round(changes, 1))

# Task 3.4: Totals per store, per day and running totals
print(week)
print(np.sum(week))
print(np.sum(week, axis=1))   # per store
print(np.sum(week, axis=0))   # per day
print(np.cumsum(days))

# Task 3.5: Growth and day-to-day change
growth = np.array([1.10, 1.05, 1.20])
print(np.round(np.prod(growth), 3))
print(np.round(np.cumprod(growth), 3))
print(np.diff(days))
print(np.diff(days, n=2))

# Task 4.1: Compare store menus with set operations
back_bay = np.array(['latte', 'mocha', 'latte', 'cold brew', 'chai'])
kendall = np.array(['latte', 'matcha', 'chai', 'chai'])
print(np.unique(back_bay))
print(np.union1d(back_bay, kendall))
print(np.intersect1d(back_bay, kendall))
print(np.setdiff1d(back_bay, kendall))
print(np.setdiff1d(kendall, back_bay))   # swapped: only Kendall's drinks (matcha)

