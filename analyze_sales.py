
def analyze_sales(sales):
    total = sum(sales)
    average = total / len(sales)
    highest_sale = max(sales)
    lowest_sale = min(sales)
    result = {
        "total" : total,
        "average" : average,
        "highest_sale" : highest_sale,
        "lowest_sale" : lowest_sale
    }
    return result
user = input("enter your sales : (seprate them with (,) ")
sales = [float(price.strip()) for price in user.split(",")]
result = analyze_sales(sales)
print(f"""
--------- total report ---------
total sales : {result["total"]}
average sales : {result["average"]}
highst_sale : {result["highest_sale"]}
lowest_sale : {result["lowest_sale"]}
""")