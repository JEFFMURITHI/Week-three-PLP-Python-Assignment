def calculate_discount(price, discount_percent):
    """Calculate final price after discount if discount >= 20%."""
    if discount_percent >= 20:
        discount_amount = (discount_percent / 100) * price
        final_price = price - discount_amount
        return final_price
    else:
        return price  



print("Welcome to the Discount Calculator!")

try:

    price = float(input("Enter the original price of the item: "))
    discount_percent = float(input("Enter the discount percentage: "))

    
    final_price = calculate_discount(price, discount_percent)


    if final_price < price:
        print(f"Discount applied! Final price is: Ksh{final_price:.2f}")
    else:
        print(f"No discount applied. Price remains: Ksh{price:.2f}")

except ValueError:
    print("Error: Please enter valid numbers for price and discount percentage.")
