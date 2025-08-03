# filter(function, collection) = return all elements that pass a condtion

grades = [90, 79, 90, 76, 67, 94, 59, 40]

passing_grades = filter(lambda x: x >= 60, grades)

for pas in passing_grades:
    print(pas)
