import random


def displayMenu():
    print("DIFFICULTY LEVEL")
    print("1. Easy")
    print("2. Moderate")
    print("3. Advanced")
    return int(input("Choose: "))


def randomInt(min_val, max_val):
    return random.randint(min_val, max_val)


def decideOperation():
    return random.choice(["+", "-"])


def isCorrect(answer, correct):
    if answer == correct:
        print("Correct!")
        return True
    else:
        print("Incorrect.")
        return False


def displayProblem(num1, num2, op):
    if op == "+":
        correct = num1 + num2
    else:
        correct = num1 - num2

    answer = int(input(f"{num1} {op} {num2} = "))

    if isCorrect(answer, correct):
        return 10

    answer = int(input("Try again: "))

    if isCorrect(answer, correct):
        return 5

    print("Wrong. The correct answer is", correct)
    return 0


def displayResults(score):
    print("\nFinal Score:", score, "/100")

    if score >= 90:
        grade = "A+"
    elif score >= 80:
        grade = "A"
    elif score >= 70:
        grade = "B"
    elif score >= 60:
        grade = "C"
    elif score >= 50:
        grade = "D"
    else:
        grade = "F"

    print("Grade:", grade)


while True:
    choice = displayMenu()

    if choice == 1:
        min_val = 0
        max_val = 9
    elif choice == 2:
        min_val = 10
        max_val = 99
    elif choice == 3:
        min_val = 1000
        max_val = 9999
    else:
        print("Invalid choice.")
        continue

    score = 0

    for i in range(1, 11):
        print(f"\nQuestion {i}")
        num1 = randomInt(min_val, max_val)
        num2 = randomInt(min_val, max_val)
        op = decideOperation()

        score += displayProblem(num1, num2, op)

    displayResults(score)

    again = input("\nPlay again? (Y/N): ").lower()
    if again != "y":
        print("Thanks for playing!")
        break