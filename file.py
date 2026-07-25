number = 10
def check_even_odd(number: int):
    if number in (2,4,6,8,10):
        print("Even")
    else:
        print("Odd")
# check_even_odd(number)

number = 108
def check_even_odd_v2(number: int):
    if number % 2 == 0:
        print("Even")
    else:
        print("Odd")
# check_even_odd_v2(number)


mark = 55
def check_result(mark: int):
    if not (0<= mark <= 100):
        print("Invalid mark. Please enter a mark between 0 and 100.")
    elif mark >= 50:
        print("Pass")
    else:
        print("Fail")

# check_result(mark)        

age = 65
def age_category(age: int):
    if (age >= 0 and age <= 12):
        print("Child")
    elif (age >= 13 and age < 19):
        print("Teenager")
    elif (age >= 20 and age <= 59):
        print("Adult")
    elif (age >= 60):
        print("Senior")
    else:
        print("Invalid age.")

# age_category(age)


grade = 60
def calculate_grade(grade: int):
    if (grade >= 80 and grade <= 100):
        print("A")
    elif (grade >= 70 and grade < 80):
        print("B")
    elif (grade >= 60 and grade < 70):
        print("C")
    elif (grade >= 50 and grade < 60):
        print("D")
    elif grade < 50:
        print("F")

# calculate_grade(grade)

#secret_number = 7
#guess = int(input("Guess the secret_number: "))
def check_guess(secret_number: int, guess: int):
    if guess < secret_number:
        print("Too low")
    elif guess > secret_number:
        print("Too high")
    else:
        print("Congratulations!")
# check_guess(secret_number, guess)  


balance = 1000
first_action = input("What do you want to do? (deposit, withdrawal, check_balance): ")
def bank_activities(deposit: int, withdrawal: int, check_balance: int):
    if first_action == "deposit":
        print("How much do you want to deposit?")
    elif first_action == "check_balance":
        print("Your balance is: {balance}")
    elif first_action == "withdrawal":
        withdrawal_amount = int(input("How much do you want to withdraw?"))
    if withdrawal_amount <= balance:
        print(f"Withdrawal successful. Your new balance is: {balance - withdrawal_amount}")
    else:
        print(f"Insufficient funds. Please enter a valid amount.")
    print("withdrawal successful. Your new balance is: {balance - withdrawal_amount}")         

# bank_activities(deposit, withdrawal, check_balance)

