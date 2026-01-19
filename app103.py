def checkifSame(number1, number2):
    if((number1^number2)!=0):
        print("It is not equal")
    else:
        print("It is equal")

number1=int(input("Enter a number: "))
number2=int(input("Enter a number: "))

checkifSame(number1, number2)