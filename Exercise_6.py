#Excerise 6
cpw = 12345 #The variables
max_attempts = 5
attempts = 0

while attempts < max_attempts: 
    #It loops until the max has been reached
    
    password =int(input("Enter in your password: ")) 
    #Get the password from the variable
    
    if password == cpw: #Checks if the password is correct
        print ("Correct Password, Welcome User!") #Prints if the password is correct
        break #Stops the loop from continuing
    else:
        attempts += 1 #Adds one to your attempt counter
        current_attempts = max_attempts - attempts 
        #This then Calculates the amount of attempts you have left
        
        if current_attempts > 0: #Checks how much attempts you have left
            print (f"Wrong password! You have {current_attempts} left." ) #prints if you still have attempts
        else:
            print ("Maximum amount of attempts has been reached.")
            #prints if you have no more attempts