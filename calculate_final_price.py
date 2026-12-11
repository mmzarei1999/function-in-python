# excersise 1 : calculate_final_price
def calculate_price(price, discount):
    final_price = price - (price * discount / 100)
    return final_price
price = float(input("enter your price : "))
discount = float(input("enter how much discount in percentage : % "))
result = calculate_price(price, discount)
print("result : ", result)