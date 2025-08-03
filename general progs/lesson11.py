# compund interest calculator

import time
# rows = int(input("enter the number of rows: "))
# column = int(input("Enter the number of columns: "))

# for i in range(rows):
#     for j in range(column):
#         print(" * ", end=' ')
#     print()


my_time = int(input("Enter the time in seconds : "))

for i in range(my_time, 0, -1):
    print(i)
    time.sleep(1)
print("TIME'S UP !!!")
