n = int(input('How many food items did you order? ')) 
total = 0 
for i in range(n):
    print('Item', i + 1)
    name = input('  Enter item name: ')
    price = float(input('  Enter price: '))
    qty = int(input('  Enter quantity: '))
    total = total + price * qty
discount = total * 5 / 100
final = total - discount
print()
print('------ FOOD BILL ------')
print('Total Amount  : Rs.', total)
print('Discount (5%) : Rs.', discount)
print('Final Bill    : Rs.', final)