def my_function(a,b):
    result1 = a + b
    result2 = a - b
    return result1, result2

addition, subtraction = my_function(5,3)

print(f"The sum of 2 numbers is {addition}.")
print(f"The difference of 2 numbers is {subtraction}.")




def calculate_discount_and_tax(amount):

    if amount > 200:
        discount = amount * 0.20
    elif amount > 100:
        discount = amount * 0.10
    else:
        discount = 0
    
    amount_after_discount = amount - discount
    
    tax = amount_after_discount * 0.08
    
    return discount, tax

amount_input = input("Enter amount spent for groceries: ")
amount = float(amount_input.replace('$', ''))

discount, tax = calculate_discount_and_tax(amount)

print(f"The discount is ${discount:.2f} and tax is ${tax:.2f}.")
