price = float(input("Enter the price:" ))
discount_percent=float(input("Enter the discount percentage:" ))

def calculate_discount(price, discount_percent):
    if discount_percent>=20:
        final_price= price-(price*(discount_percent/100))
    else:
        final_price=price
    return final_price

print(f"The price to pay is {calculate_discount(price,discount_percent)}")