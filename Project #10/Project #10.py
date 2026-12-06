# ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~
# Name: Thomas Butler
# Date: 04-12-2026
# Project: Project 10
# Status: Production
# Class: COSC 1336 (20)
# ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~
#       Project Objectives
# ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~
# Calculates a patient’s hospital bill based on:
#       the number of days stayed
#       surgeries performed
#       medications administered
# ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~

# This function will display the project header
def projectStart():
    print('\nStart of Project 10')
    print('Written by: Thomas Butler')
    print('Date: 04-12-2026')
    print(squigglyWrap('Medical Billing Program'))

# This function will display the project footer
def projectEnd():
    print(squigglyWrap('End of Project 10'))

# This function adds squiggly borders
def squigglyWrap(text):
    squiggly = '~ ' * 25 + '~'
    wrapped = '\n' + squiggly + '\n\t' + text + '\n' + squiggly + '\n'
    if text == '':
        return squiggly
    else:
        return wrapped

# This function will return a string input from the user, validated to be non-empty and converted to uppercase
def getStringData(prompt):
    while(True):
        value = input(prompt)
        if value != '':
            return value.upper()
        else:
            print('\tERROR:\tThis cannot be left empty\n')

# This function will return an integer input from the user
def getIntegerData(prompt):
    while (True):
        try:
            value = int(input(prompt))
            if 0 < value:
                return value
            else:
                print('\tERROR:\tNumber must be positive.')
        except ValueError:
            print('\tERROR:\tPlease enter numbers ONLY!')

# This function will return a float input from the user
def getFloatData(prompt):
    while (True):
        try:
            value = float(input(prompt))
            if 0 < value:
                return value
            else:
                print('\tERROR:\tNumber must be positive.')
        except ValueError:
            print('\tERROR:\tPlease enter numbers ONLY!')

# This function will return a string input from the user
def getMenuSelection(menu):
    
    #initialize empty list to hold the menu selection
    buttons = []

    #iterate through the menu and display the options to the user
    for each in menu:

        #get the first letter of each option and add it to the buttons list
        initial = each.split().pop()
        if initial not in buttons:
            buttons.append(initial)
        else:
            buttons.append(initial.pop())

        #display the button and its description to the user
        print('\t' + initial + ' - ' + each)

    #display the exit option to the user
    print('\tX - Exit')

    # Prompt User to select
    while (True):
        value = input('Please select from the above:')
        value = value.upper()

        #return selected if valid
        if (value in buttons):
            return menu.index(buttons[value])

        #exit condition
        elif (value == 'X'):
            return 'Exit' #len(buttons)

        #if selection invalid, notify and loop again
        else:
            print('\tERROR:\tPlease Enter a valid selection: ' + ', '.join(buttons))

# This function will display the reults
def displayResults(total):
    print(f'\nTotal Hospital Bill: ${total:.2f}')

class PatientAccount(object):
    def __init__(self, daysStayed, surgeriesPerformed, medicationsAdministered):
        #self.patientName = name
        self.daysStayed = 0
        self.totalCharges = 0

    def setName(self, name):
        self.patientName = name

    def dayCharge(self, days):
        self.daysStayed += days
        self.totalCharges += days * 1000

    def addSurgeryCharge(self, cost):
        self.totalCharges += cost

    def addMedicationCharge(self, cost):
        self.totalCharges += cost

    def getTotalCharges(self):
        return self.totalCharges

    def treatment(self, fileName):

        # Reads from a file (surgery.txt) containing surgery types and costs (comma-separated).
        file = open(fileName, "r")
        surgeryData = file.read()
        file.close()

        #split data by line and assign to list variable
        surgeryList = surgeryData.split('\n')

        #loop til exit
        while(True):

            # Allows the user to select a surgery type.
            selection = getMenuSelection(surgeryList)
            
            #exit condition
            if selection == "Exit":
                pass

            else:
            # Retrieves the associated cost and adds it to the patient’s account.
            print(f'Adding {selection} to Total Charges for {self.patientName}')
            self.addSurgeryCharge(surgeryList[selection])

    def getDaysStayed

def main(): 
    # Calls function to display the start of project
    projectStart()

    #get patient name from user
    patientName = getStringData('Welcome to Ally Baba Hospital Billing Program\n\n\tPlease enter name of patient:\t')

    #instantiate patient object and set name from above
    PatientAccount.setName(patientName)
    
    print(squigglyWrap('\tMain Menu'))
    mainMenu = ['Surgery type', 'Medication type', 'Number of hospital days']

    #loop
    while True:
        # Menu for user to select from
        selection = getMenuSelection(mainMenu)


        # Call function corresponding to user selection
        if selection == 'Surgery type':
            PatientAccount.treatment("surgery.txt")

        # Call function for        
        elif selection == 'Medication type':
            PatientAccount.treatment("pharmacy.txt")

        # Call function for        
        elif selection == 'Number of hospital days':

        # Call function for        
        #elif selection == 3:

                 
        # Exit the program if user selects X
        if selection == 'X':
            break

        # Get the number of days stayed, surgeries performed, and medications administered
        daysStayed = getIntegerData('Please enter the number of days stayed:\t')
        surgeriesPerformed = getIntegerData('Please enter the number of surgeries performed:\t')
        medicationsAdministered = getIntegerData('Please enter the number of medications administered:\t')

        # Calculate the total hospital bill
        total = (daysStayed * 1000) + (surgeriesPerformed * 5000) + (medicationsAdministered * 200)

        # Display the results
        displayResults(total)
    # Menu for user to select from
    selection = getMenuSelection(squigglyWrap('Select an option:\n\tS - Surgery\n\tM - Medication\n\tD - Days Stayed\n\tX - Exit\n\tSelection:\t'))
 

    

    # Calls function to display the start of project
    projectEnd()
      
main() # calling the function main()


