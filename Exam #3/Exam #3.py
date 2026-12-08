 # ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~
# Name: Thomas Butler
# Date: 04-12-2026
# Project: Exam 3
# Status: Production
# Class: COSC 1336 (20)
# ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~
#       Project Objectives
# ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~
# Project Objectives
#   a program that collects, processes, and displays student grades in a
#   clean and organized format using classes and a list of student objects.
# ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~ ~

# This function will display the project header
def projectStart():
    print('\nStart of Exam 3 Project')
    print('Written by: Thomas Butler')
    print('Date: 06-12-2026')
    print(squigglyWrap('Ally Baba Grading Program'))

# This function will display the project footer
def projectEnd():
    print(squigglyWrap('End of Exam 3 Project'))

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
        except ValueError:
            print('\tERROR:\tPlease enter positive whole numbers ONLY!')

# This function will return a float input from the user
def getScores():
    scores = []
    while (len(scores) < 3):
        try:
            value = float(input(f'Please enter Exam #{len(scores) + 1} Score:\t'))
            
            #if valid, append to scores list
            if value >= 0 and value <= 105:
                scores.append(value)

            else:
                print('\tERROR:\tPlease enter a score between 0 and 105')
        except ValueError:
            print('\tERROR:\tPlease enter a score between 0 and 105')

    #return list of exam scores
    return scores

# This function will return a string input from the user
def getStringData(prompt):
    value = input(prompt)
    return value

#defining student class
class Student(object):
    
    #constructor for the Student class
    def __init__(self, name):
        self.studentName = name
        self.examOne = 0
        self.examTwo = 0
        self.examThree = 0
        #self.avgScore = 0

    #method averaging scores
    def average(self):
        avgScore = sum([self.examOne, self.examTwo, self.examThree]) / 3
        return avgScore

    #method to letter-ify the average score
    def getletterScore(self):
        if self.avgScore >= 90:
            letter = 'A'
        elif self.avgScore >= 80:
            letter = 'B'
        elif self.avgScore >= 70:
            letter = 'C'
        elif self.avgScore >= 60:
            letter = 'D'
        elif self.avgScore < 60:
            letter = 'F'
        return letter

    #getter methods for the Student class
    def getName(self):
        return self.studentName
    def getAvgScore(self):
        return self.avgScore
    def getExamScores(self):
        return [self.examOne, self.examTwo, self.examThree]

    #setter methods for the Student class
    def setName(self, name):
        self.studentName = name
    def setExamScores(self, examScores):
        self.examOne = examScores[0]
        self.examTwo = examScores[1]
        self.examThree = examScores[2]
        self.avgScore = self.average()

    #print method 
    def __str__(self):
        return f' {self.studentName}\t\t\t\t {self.examOne}\t\t {self.examTwo}\t\t {self.examThree}\t\t {self.avgScore:.2f}\t\t {self.getletterScore()}'

#display info function
def displayStudentInfo(student):
    print(student)

#sort function for the list of students
def sortStudentsByAverage(studentList):
    studentList.sort(key=Student.average)
    return studentList

def main(): 
    # Calls function to display the start of project
    projectStart()

    #initialize empty list to hold student objects
    studentList = []

    # Prompt User for Class Size
    classSize = getIntegerData('\tPlease enter the number of students in the class:\t')

    #iterate through the number of students in the class/list
    for each in range (0, classSize):
    
        # Prompt User for Student's Name
        name = getStringData('\n\tPlease enter the student\'s name:\t')
        
        # instantiate this Student
        thisStudent = Student(name)

        # Prompt User for Student's Exam Scores
        examScores = getScores()
        
        # set the exam scores for this Student
        thisStudent.setExamScores(examScores)

        # append this Student to list of students
        studentList.append(thisStudent)

    # sort the list of students by average score
    studentList = sortStudentsByAverage(studentList)

    # Display Student Information
    print(squigglyWrap('\tStudent Information'))
    print('Name\t\t\t\tExam 1\t\tExam 2\t\tExam 3\t\tAverage\t\tLetter Grade')
    
    #iterate through class list to display each student's info
    for each in studentList:
        displayStudentInfo(each)

    # Calls function to display the start of project
    projectEnd()
      
main() # calling the function main()



