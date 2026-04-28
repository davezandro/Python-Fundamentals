# Create a variable named 'message' and assign it a string
from venv import create


message = "Hello, Python!"

# Create a variable named 'score' and assign it a number
# score = 100

# Print the outcomes
print(message)
# print(score)

score = 56
print(score)

pi = 3.14
print(pi)

# list
guru_fellows =["emma", "david","nsanse","blessed","charles", "innocent"]
print(guru_fellows)
print(guru_fellows[1])
print(guru_fellows[-2])

# tuple
thistuple = ("apple", "banana", "cherry")
print(thistuple)

# set
thisset = {"apple", "banana", "cherry"}
print(thisset)

# dictionaries
thisdict = {
  "name": "David",
  "height": "6.5",
  "school": "ekpoabasi"
}
print(thisdict)

# if statement
a = 33
b = 200
if b > a:
  print("b is greater than a")

#multiple if statement
age = 20
if age >= 18:
  print("You are an adult")
  print("You can vote")
  print("You have full legal rights")

# else statement
a = 200
b = 33
if b > a:
  print("b is greater than a")
elif a == b:
  print("a and b are equal")
else:
  print("a is greater than b")

#   else without if statement
a = 200
b = 33
if b > a:
  print("b is greater than a")
else:
  print("b is not greater than a")

  

file_type = input("Enter the file type (jpg, png, pdf): ")
file_size = int(input("Enter the file size (in megabytes): "))
#file_type = "pdf"

if file_size == 0:
    print("The file is empty.")

elif file_size > 5:
    print("The file is too large.")

elif file_type == "exe":
    print("The file is an executable and not allowed.")

elif file_type not in ["jpg", "png", "pdf"]:
    print("The file type is not supported.")

else:
    print("The file is valid and can be uploaded.")

# basic  paypment processing System

# write a python program that ask a user ro enter the amount there want to withdraw??

# the program should:
# 1. if the amount is less than or equal to the balance, rint payment successful
# 2. if the amount is greater than the balance, print insufficient funds
# 3. if the amount is less than or equal to 0, print invalid account balance
# 4. if there is no network "service temporarily not available"

# ...existing code...
# basic payment processing System

Balance = 5_000_000  # use an int (5 million)
is_network_available = True  # set False to simulate no network

if not is_network_available:
    print("Service temporarily not available.")
else:
    try:
        amount = float(input("Enter an amount to withdraw: "))
    except ValueError:
        print("Invalid amount entered.")
    else:
        if amount <= 0:
            print("Invalid withdrawal amount (must be > 0).")
        elif amount > Balance:
            print("Insufficient balance.")
        else:
            Balance -= amount
            print("Payment successful. New balance:", Balance)
# ...existing code...50


users = ["admin", "editor", "guest", "unknown"]

for user in users:
    if user == "admin":
        print("Welcome, admin! You have full access.")
    elif user == "editor":
        print("Welcome, editor! You can edit content.")
    elif user == "guest":
        print("Welcome, guest! You have limited access.")
    else:
        print(f"Welcome, {user}! Your access level is unknown.")


correct_pin = "1234"
attempts = 0
while attempts < 4:
    pin = input("Enter your PIN: ")
    if pin == "":
        print("No PIN entered. Please try again.")
    elif pin != correct_pin:
        attempts += 1
        print(f"Incorrect PIN. You have {4 - attempts} attempts left.")
    else:
        print("PIN accepted. Access granted.")
        break

def welcome_message():
    print("Welcome to the Python programming world!")
welcome_message()

def notify_user(name,status):
    if status =="paid":
        print(f"Hello {name}, your payment was successful!")

    elif status == "pending":
        print(f"Hello {name}, your payment is pending. Please wait for confirmation.")

    elif status == "failed":
         print(f"Hello {name}, your payment failed. Please try again.")
        
    else:
         print(f"hello {name}, unknown payment status: {status}. Please contact support.")

notify_user("David", "paid")
notify_user("Emma", "pending")
notify_user("Innocent", "failed")

                                    # ASSIGNMENT
# create a student grading system that  has the parameter: student score, attendance, and assignment submitted. thae condition that the system should check are:
# 1. If the student score is greater than or equal to 70, print exellent
# 2. if score is greater than or equal to 60 but less than 70, print good
# 3. if score is greater than or equal to 50 but less than 60, print average
# 4. if score is greater than or equal to 50, print pass
# 5.if score is greater than or equal to 45 but less than 50, print fair
# 6. if score is less than 45, print fail



def calculate_grade():
    # Asking for user input
    try:
        name = input("Enter student name: ")
        score = float(input("Enter exam score (0-70): "))
        attendance = float(input("Enter attendance percentage (0-100): "))
        assignments = int(input("Enter number of assignments submitted: "))
    except ValueError:
        print("Invalid input. Please enter numbers for score, attendance, and assignments.")
        return

    # Logical Adjustments based on parameters
    final_score = score
    
    if attendance >= 90:
        final_score += 2
        print("Bonus: +2 points for high attendance!")
        
    if assignments < 1:
        final_score -= 5
        print("Penalty: -5 points for low assignment submission.")

    # Cap the score at 100
    final_score = min(final_score, 100)

    print(f"\n--- Final Results for {name} ---")
    print(f"Adjusted Score: {final_score}")

    # Grading Logic
    if final_score >= 70:
        print("Grade: Excellent")
    elif final_score >= 60:
        print("Grade: Good")
    elif final_score >= 50:
        print("Grade: Average")
    elif final_score >= 45:
        print("Grade: Fair")
    else:
        print("Grade: Fail")

    

# Calling the function to start the program
calculate_grade()


class Car:
    def __init__(self, brand, color):
        self.brand = brand
        self.color = color
     
        car1 = Car("Toyota", "Red")
        car2 = Car("Honda", "Blue")
        print("Car 1:", car1.brand, car1.color)
        print("Car 2:", car2.brand, car2.color)

class Book:
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages

book1 = Book("The Great Gatsby", "F. Scott Fitzgerald", 180)
book2 = Book("To Kill a Mockingbird", "Harper Lee", 281)
book3 = Book("1984", "George Orwell", 328)

# print the objects
print(f"Book 1: {book1.title} by {book1.author}, {book1.pages} pages")
print(f"Book 2: {book2.title} by {book2.author}, {book2.pages} pages")
print(f"Book 3: {book3.title} by {book3.author}, {book3.pages} pages")

#                                    ASSIGNMENT
#                             class phone:
#                                 attribute: brand, model, price.
#                             create atleast three object of the phone
#                             then print out the details
class phone:
    def __init__(self, brand, model, price):
        self.brand = brand
        self.model = model
        self.price = price

# Create at least three objects of the phone class
phone1 = phone("Apple", "iPhone 14", 999)
phone2 = phone("Samsung", "Galaxy S23", 899)
phone3 = phone("Google", "Pixel 7", 699)

# Print out the details
print(f"Phone 1: Brand - {phone1.brand}, Model - {phone1.model}, Price - ${phone1.price}")
print(f"Phone 2: Brand - {phone2.brand}, Model - {phone2.model}, Price - ${phone2.price}")
print(f"Phone 3: Brand - {phone3.brand}, Model - {phone3.model}, Price - ${phone3.price}")

# Task 1: Loan Approval System
def check_loan_eligibility(age, income, credit_score, has_criminal_record):
    if age < 18:
        return "Rejected: Age must be 18 or older."
    if income < 50000:
        return "Rejected: Income must be at least 50,000."
    if credit_score < 600:
        return "Rejected: Credit score must be at least 600."
    if has_criminal_record:
        return "Rejected: No criminal record allowed."
    return "Approved: Loan approved."
 






       