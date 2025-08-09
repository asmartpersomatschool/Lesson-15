# Write a program to create a function name well wishes that will give output hello, how are you!
def well_wishes():
    print("Hello!")
    print("How is your day going?")
    print("My name is Ishan and I am in 8th Grade.")
    print("I live in the US.")
    print("My hobbies are playing the saxophone and coding.")
well_wishes()
# Write a program to display the weather in autumn and spring :
def weather_condition():
    print("The weather is pleasant in:", winter)
    print("The weather is same in", fall)
def weather_winter():
    print("In winter, the weather is very cold and snows sometimes.")
def weather_summer():
    print("But, in the summer, the weather is very hot outside and can give you a sunburn.")
winter = "fall"
fall = "winter"
weather_condition()
weather_winter()
weather_summer()
# Write a program to make a calculator : For making a calculator create four functions add, subtract, multiply, divide. Ask for a choice from users which operation they want to perform. Take user input whatever operation they want to perform And call that function accordingly.
def add(P, Q):
    return P + Q
def subtract(P, Q):
    return P - Q
def multiply(P, Q):
    return P * Q
def divide(P, Q):
    return P / Q

print("Please select your operation to perform.")
print("1. Add")
print("2. Subtract")
print("3. Multiply")
print("4. Divide")

choice = input("Please enter either (1/ 2/ 3/ 4): ")

num_1 = int(input("Please enter your first number: "))
num_2 = int(input("Please enter your second number: "))

if choice == "1":
    print(num_1, " + ", num_2, " = ", add(num_1, num_2))
elif choice == "2":
    print(num_1, " - ", num_2, " = ", subtract(num_1, num_2))
elif choice == "3":
    print(num_1, " * ", num_2, " = ", multiply(num_1, num_2))
elif choice == "4":
    print(num_1, " / ", num_2, " = ", divide(num_1, num_2))