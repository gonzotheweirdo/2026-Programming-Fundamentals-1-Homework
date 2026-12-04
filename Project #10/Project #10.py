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

    while (True):
        value = input('Please select from the above:')
        value = value.upper()
        if (value in buttons):
            return buttons.index(value)
        elif (value == 'X'):
            return len(buttons)
        else:
            print('\tERROR:\tPlease Enter a valid selection: ' + ', '.join(buttons))

# This function will display the reults
def displayResults(total):
    print(f'\nTotal Hospital Bill: ${total:.2f}')

class PatientAccount:
    def __init__(self, name, daysStayed, surgeriesPerformed, medicationsAdministered):
        self.patientName = name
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

    def surgery(self):
        # Reads from a file (surgery.txt) containing surgery types and costs (comma-separated).
        file = open("surgery.txt", "r")
        surgeryData = file.read()
        file.close()

        # Allows the user to select a surgery type.
        selection = getSurgeryMenu(squigglyWrap('Please select a surgery type:\n\tT - Thyroidectomy\n\tM - Mastectomy\n\tB - Biopsy\n\tH - Heart Bypass\n\tE - Endoscopy\n\tX - Exit\nSelection:\t'))
        
        # Retrieves the associated cost and adds it to the patient’s account.
        

        pass

def main(): 
    # Calls function to display the start of project
    projectStart()

    #loop
    while True:
        # Menu for user to select from
        selection = getMainMenu(squigglyWrap('Select an option:\n\tS - Surgery\n\tM - Medication\n\tD - Days Stayed\n\tX - Exit\n\tSelection:\t'))
        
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
    selection = getCharData(squigglyWrap('Select an option:\n\tS - Surgery\n\tM - Medication\n\tD - Days Stayed\n\tX - Exit\n\tSelection:\t'))
 

    

    # Calls function to display the start of project
    projectEnd()
      
main() # calling the function main()


