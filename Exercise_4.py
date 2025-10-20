#Exercise 4
countries = ["France", "Germany", "Italy", "Spain", "United Kingdom",
             "Portugal", "Netherlands", "Belgium", "Sweden", "Norway"]#matches the list in the capitals.
capitals = ["Paris", "Berlin", "Rome", "Madrid", "London","Lisbon", "Amsterdam", "Brussels", "Stockholm", "Oslo"]

for i in range(len(countries)): #Creates a loop that repeats for each country in the variable
    a = input(f"What is the capital of {countries[i]}? ").strip() #{countries[i]} replaces the current country name, strip()removes unnecesary spacings.
    if a.lower() == capitals[i].lower():#capitals[i] retrieves the string at the index i. It then checks if it's correct, .lower() makes it so capitalization doesn't matter. 
        print("The answer you have provided is correct!")#This tells if the input is correct 
    else:
        print(f"The answer you have provided is wrong! The capital of {countries[i]} is {capitals[i]}.")
#this tells if the input is wrong and it says the right capital for the country.