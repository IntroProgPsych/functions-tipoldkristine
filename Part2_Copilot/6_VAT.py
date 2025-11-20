# Write a function apply_vat(price) that returns the price including 19% VAT.
# Ask the user for a price and print the result.

# Write your code here:

price = float(input("Enter the price: "))
def apply_vat(price):
    vat_rate = 0.19
    return price * (1 + vat_rate)
print("Price including VAT:", apply_vat(price))
