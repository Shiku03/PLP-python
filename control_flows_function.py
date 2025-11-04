def calculate_discount(price,discount_percentage):
    if discount_percentage >=20:
        discount= discount_percentage/100 *price
        final_price=float(price-discount)
        print(f"Final price is : {final_price}")
    else:
        print(f"No discount applied. Final price is {price}")

user_input_price = input("Enter the price: ")
user_input_discount=input("Enter the discount percentage: ")

price=user_input_price
discount_percentage=user_input_discount

try:
        price = float(price)
        discount_percentage= float(discount_percentage)
        calculate_discount(price,discount_percentage)
except:
    print("Invalid input for price. Please enter a numeric value.")

