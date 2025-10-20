#Exercise 8
names = ["Jake", "Zac", "Ian", "Ron", "Sam", "Dave"]

# Ask the user for the search term
search_name = input("Enter the name you want to search for: ")

# Check if the name exists in the list
if search_name in names:
    print(f"{search_name} was on the list!")
else:
    print(f"{search_name} was not on the list.")
    