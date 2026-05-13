import numpy as np
import numpy_financial as npf
import matplotlib.pyplot as plt

# Initial input data
apartment_price = 120000
# [stem-calculative-problem-solving]. 5% == 0.05 in decimal form, which is the standard way to represent growth rates in calculations.
annual_growth_rate = 0.05
years = 5
months = years * 12

# 1. Calculate future apartment price after 5 years
new_apartment_price = apartment_price
for _ in range(years):
    profit = new_apartment_price * annual_growth_rate
    new_apartment_price = new_apartment_price + profit
future_apartment_price = new_apartment_price

print(f"✅ Future price of the apartment: PLN {future_apartment_price:.2f}")


# Bank deposit details
annual_rate_deposit = 0.12
monthly_rate_deposit = annual_rate_deposit / 12

# 2. Calculate required monthly deposit (PMT)
# We pass -future_apartment_price because we want to accumulate this positive balance target
monthly_deposit = -npf.pmt(rate=monthly_rate_deposit, nper=months, pv=0, fv=future_apartment_price)
print(f"✅ Required monthly deposit: PLN {monthly_deposit:.2f}")

# Using vanilla Python
accumulated_deposit_value = 0

for _ in range(months):
    accumulated_deposit_value = accumulated_deposit_value + (monthly_rate_deposit * accumulated_deposit_value)
    accumulated_deposit_value = accumulated_deposit_value + monthly_rate_deposit

monthly_deposit_manual = (future_apartment_price * monthly_rate_deposit) / accumulated_deposit_value
print(f"✅ Required monthly deposit (Using vanilla Python): PLN {monthly_deposit_manual:.2f}")



# Preparing the calendar and charts

# Create monthly timeline array (from month 0 to 60)
time_months = np.arange(0, months + 1)

# Linear appreciation of the apartment over 60 months
apartment_price_trend = apartment_price + (future_apartment_price - apartment_price) * (time_months / months)

# Cumulative bank balance calculation month-by-month
deposit_balance_trend = np.zeros(months + 1)

for i in range(1, months + 1):
    # Previous balance grows by interest + new monthly payment added at month-end
    deposit_balance_trend[i] = deposit_balance_trend[i-1] * (1 + monthly_rate_deposit) + monthly_deposit


# Plotting configuration
plt.figure(figsize=(10, 6))
plt.plot(time_months, apartment_price_trend, label='Apartment Price (Linear)', color='tab:red', linewidth=2)
plt.plot(time_months, deposit_balance_trend, label='Saved Deposit Value', color='tab:blue', linewidth=2, linestyle='--')

plt.title('Apartment Price Growth vs. Monthly Savings Accumulation', fontsize=14, fontweight='bold')
plt.xlabel('Timeline (Months)', fontsize=12)
plt.ylabel('Value (PLN)', fontsize=12)
plt.grid(True, linestyle=':', alpha=0.6)
plt.legend(fontsize=11)
plt.xlim(0, months)

# Save the visualization structure
plt.savefig('apartment_savings_plot.png', dpi=300)

print(1875.28 * 60)













# import time
# exams = np.asarray([[100, 200, 50, 400], [50, 0, 0, 100], [350, 100, 50, 200]])
# print(exams)

# my_list = [i for i in range(1000000)]

# my_array = np.arange(1000000)

# start_time = time.time()
# for _ in range(10):
#     my_list2 = [x**2 for x in my_list]
# end_time = time.time()
# print(f"Time taken for list comprehension: {end_time - start_time} seconds")


# start_time = time.time()
# for _ in range(10):
#     my_array_2 = my_array **2
# end_time = time.time()
# print(f"Time taken for NumPy array operation: {end_time - start_time} seconds")

# print(my_list)

# one_dim = np.array([1,2,3,4])
# one_dim_vertical = one_dim.reshape(-1, 1)
# print(one_dim_vertical)

# one_dim_horizontal = np.array([[1,2,3,4]])
# # print(one_dim_horizontal.shape)
# one_dim_vertical = one_dim_horizontal.reshape(-1, 1)
# print(one_dim_vertical)

# two_dim = np.array([[100, 200, 50, 400], [50, 0, 0, 100], [350, 100, 50, 200]])

# print("len: " + str(len(two_dim)))
# print("shape: " + str(two_dim.shape))
# print("ndim: " + str(two_dim.ndim))
# print(np.zeros((5,3)))

# arr_01 = np.array([5, 10, 20])
# print(arr_01, arr_01.dtype)
# arr_02 = np.array([5, 10, 20.0])
# print(arr_02, arr_02.dtype)
# arr_03 = np.array([5, 10, '20'])
# print(arr_03, arr_03.dtype)
# print(np.random.randint(1,10,10))
# matrix = np.tile(np.arange(5), (5, 1))
# print(matrix)



# columns = np.arange(5).reshape(-1, 1)

# print(columns)

# matrix = np.tile(columns, 5)

# matrix = np.tile(np.arange(5).reshape(-1, 1), 5)

# Wyświetlenie macierzy
# print("Wygenerowana macierz:")
# print(matrix)


# import numpy as np
# my_arr = np.arange(21)
# print(my_arr[5:15:5])

# two_dim = np.array([[0,10,20],[5,15,25],[100,200,300]])



# vals = np.array([100,5,0])
# select = np.random.randint(0,3,size=(4,3))
# print(vals[[1,0,2]])

# arr = np.arange(10)
# slice_of_arr = arr[:5]
# slice_of_arr[:] = 99

# matrix = np.arange(9).reshape(3, 3)
# print(matrix)
# matrix[-1, -1] = 999
# print('\n', matrix)
# matrix[1:, 1:] = 0
# print('\n', matrix)

# arr = np.arange(0,50,5)
# print(arr[(arr<10) | (arr>=20)])

# matrix = np.ones((4, 4), dtype=bool)
# np.fill_diagonal(matrix, False)
# print(matrix)

# import numpy as np
# import numpy_financial as npf
# import matplotlib.pyplot as plt

# arr = np.arange(20).reshape(4,5)
# # print(arr[arr.sum(axis=1)>10,2:])
# print(arr[2, 2:][arr[:, 2:].sum(axis=0) > 30])


# a = np.array([97,101,105,111,117,125])
# b = np.array(['a','e','i','o','u','y'])

# filtered_b = b[(a > 100) & (a < 110)]
# print(filtered_b)


# matrix = np.array([[0, 4, 1], [2, 0, 4]])
# min_vals = matrix.min(axis=1)
# max_vals = matrix.max(axis=1)
# print("Matrix:")
# print(matrix)
# print("Minimum values per row:", min_vals)
# print("Maximum values per row:", max_vals)


# arr = np.arange(11)
# arr[(arr > 3) & (arr < 8)] *= -1
# # print(arr)

# macierz_1 = np.array([[1,3,6],
#                       [7,1,1],
#                       [7,2,7]])

# # print(f'Macierz 1\n{macierz_1}')
# macierz_2 = np.array([[-9,3,7],
#                       [7,3,1],
#                       [-1,-9,5]])

# # print(f'Macierz 2\n{macierz_2}')

# print(macierz_1.dot(macierz_2))

# print(np.random.randint(1,100,10))

# matrix = np.array([[0, 4, 1], [2, 0, 4]])
# min_vals = matrix.min(axis=1)
# max_vals = matrix.max(axis=1)
# print("Matrix:")
# print(matrix)
# print("Minimum values per row:", min_vals)
# print("Maximum values per row:", max_vals)
# Z = np.random.uniform(0, 1, 10)
# closest_value = Z[np.argmin(np.abs(Z - 0.5))]
# print(f"Vector Z: {Z}")
# print(f"Closest to 0.5: {closest_value}")

# vector = np.random.rand(20)
# vector[np.argmax(vector)] = 0
# print(vector)

# Create a sample array with mixed integers and floats
# arr = np.array([5, 0.0249139, 0.11873564, 0., 0.72321586, 11308494, 0.29931472, 0.24439968, 0.61251754, 4])

# # Method 1: Using astype(int)
# integer_parts_1 = arr.astype(int)
# print("Method 1 (astype(int)):")
# print(integer_parts_1)

# # Method 2: Using np.trunc()
# integer_parts_2 = np.trunc(arr)
# print("\nMethod 2 (np.trunc()):")
# print(integer_parts_2)

# # Method 3: Using np.floor()
# integer_parts_3 = np.floor(arr)
# print("\nMethod 3 (np.floor()):")
# print(integer_parts_3)

# arr2d = np.array([np.arange(1,6),np.arange(6,1,-1)]).reshape(5,2)
# print(arr2d)
# print(np.sort(arr2d,axis=0))


# dt = np.dtype([('student','S10'),('exam1',int),('exam2',int)])

# a = np.array([("Student A",89,74),("Student B",85,56),
#               ("Student C", 93,44), ("Student D",83,92)],dtype=dt)

# print(np.sort(a,order='exam2')[-1][0])

# print(np.sort(a, order='exam2')[::-1])


# wektor = np.linspace(0, 1, 12)[1:-1]
# print(wektor)

# macierz = np.arange(9).reshape(3, 3)
# print(macierz)
# # macierz[2, 2] = 999
# macierz[2:, 2:] = 0
# print('\n', macierz)

# arr = np.arange(20).reshape(4,5)
# print(arr)
# print('\n')
# print(arr[[3,0,1],:3])

# import numpy_financial as npf
# import matplotlib.pyplot as plt
# import matplotlib
# matplotlib.use('Agg')

# number_of_months = 12
# interest = 0.0675
# number_of_years = 30

# amount_of_money = 200000

# monthly_rate = interest / number_of_months  # konwersja stopy do okresu miesięcznego
# number_of_payments = number_of_years * number_of_months  # liczba wszystkich okresów

# the_360_periods = np.arange(1,number_of_payments+1,dtype=int)

# interest_equal = - np.around(npf.ipmt(monthly_rate,the_360_periods,number_of_payments,amount_of_money),2)
# interest_equal[:10]

# np.set_printoptions(suppress=True)

# intrest_decreasing = np.around(np.zeros(number_of_payments)+(amount_of_money/number_of_payments),2)
# intrest_decreasing[:10]

# balance_left = np.zeros(number_of_payments) + amount_of_money
# current_balance = np.around(balance_left - np.cumsum(intrest_decreasing),2)
# current_balance[[0,1,2,-3,-2,-1]]

# np.cumsum(intrest_decreasing)[:10]

# balance_open = current_balance + intrest_decreasing

# interest_decreasing = np.around(balance_open * monthly_rate,2)
# interest_decreasing[:10]


# print("Wartość odsetek do zapłaty w wariancie kredytu w równych ratach wynosi: " + str("{:.2f}".format(interest_equal.sum())))
# print("Wartość odsetek do zapłaty w wariancie kredytu w ratach malejących wynosi: " + str("{:.2f}".format(interest_decreasing.sum())))


# plt.plot(interest_equal.cumsum(),label='raty równe')
# plt.plot(interest_decreasing.cumsum(),label='raty malejące')
# plt.legend()
# plt.xlabel('Liczba okresów')
# plt.ylabel('Skumulowana wartość odsetek')
# plt.savefig('plot.png')