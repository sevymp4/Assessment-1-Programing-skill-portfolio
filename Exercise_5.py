#Exercise 5
Calendar = {'Jan': 31,'Feb': 28,'March': 31,'April': 30,'May': 31,'June': 30,
             'July': 31, 'August': 31,'Sept': 30,'Oct': 31,'Nov':30,'Dec':31}

#Prints out the months
print ("Please pick a month:")
for key in Calendar.keys():
    print(key)

# Ask user for a month
month = input("Enter the month: ")

# Check if the month is valid
if month in Calendar:
    print(f"The month of {month} has {Calendar[month]} days.")
else:
    print("Invalid month!")
    
# Check for leap year
if month == 'Feb' and month in Calendar:
    year = int(input("Enter the year: "))
    if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
        print(f"{month} in {year} has 29 days (leap year).")
    else:
        print(f"{month} in {year} has 28 days.")
        
