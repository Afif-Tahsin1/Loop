num1 = int(input("Write the first number: "))
num2 = int(input("Write the second number: "))
num3 = int(input("Write the third number: "))
print(f"First number: {num1}")
print(f"Second number: {num2}")
print(f"Third number: {num3}")
if num1 > num2 and num1 > num3 :
    print("number1 is greater number")
elif num2 > num3 and num2 > num1 :
    print("number2 is greater")
elif num3 > num2 and num3 > num1 :
    print("number3 is greater")
else :
    print("\033[31mSomething is wrong")