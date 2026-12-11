# calculate and check numbers :
def check_number(number):
    if number %2 == 0 :
        return "even"
        print("even")
    else :
        return "odd"
        print("odd")
number = int(input("enter random do you think it is odd or even : "))
result = check_number(number)
print("your random number is : ", result)
        