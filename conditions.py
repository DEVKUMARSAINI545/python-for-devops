# day_of_week = input("Enter the day of week \n").lower()
# day_of_week = input("Enter the day of week \n").upper()

# if day_of_week == "saturday" or day_of_week == "sunday":
#     print("I will learn Live devops")
# else:
#     print("I will make projects")
# # print(day_of_week)
num1 = int (input("Enter your first number: "))
num2 = int (input("Enter your second number: "))
choice = input("Enter the operator")

if choice == "+":
    print("add" , num1 + num2)
elif choice =="-":
    print("sub",num1 - num2)
elif choice == "*":
    print("Multiply", num1 * num2)
else:
    print("Wrong operator")