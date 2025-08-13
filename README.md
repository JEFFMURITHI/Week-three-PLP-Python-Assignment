# Discount Calculator Program

## 📌 Description
This is a simple Python program that calculates the final price of an item after applying a discount.  
It only applies the discount if the discount percentage is **20% or higher**.  
If the discount is less than 20%, the original price remains unchanged.

The program:
- Accepts the **original price** and **discount percentage** as input from the user.
- Uses a function called `calculate_discount(price, discount_percent)` to process the calculation.
- Returns and displays the **final price** after applying the discount (if eligible).
- Handles invalid input gracefully with error messages.

---

## 🚀 Features
- **User-friendly**: Clear prompts and feedback messages.
- **Input validation**: Catches non-numeric inputs.
- **Conditional discount logic**: Only applies discounts of 20% or more.
- **Formatted output**: Displays final prices with two decimal places.

---

## 🛠️ How It Works
1. The user is prompted to enter:
   - The **original price** of the item.
   - The **discount percentage**.
2. The program checks:
   - If `discount_percent >= 20` → applies discount.
   - Else → returns the original price without changes.
3. The result is printed in a currency-friendly format.

---


