name1 = input('Enter product 1 name: ') 
qty1 = int(input('Enter quantity: ')) 
price1 = float(input('Enter price: ')) 
name2 = input('Enter product 2 name: ') 
qty2 = int(input('Enter quantity: ')) 
price2 = float(input('Enter price: ')) 
name3 = input('Enter product 3 name: ') 
qty3 = int(input('Enter quantity: ')) 
price3 = float(input('Enter price: ')) 
total1 = qty1 * price1 
total2 = qty2 * price2 
total3 = qty3 * price3 
grand_total = total1 + total2 + total3 
print() 
print('------------------ BILL ------------------') 
print('Product     Qty     Price     Total') 
print('------------------------------------------') 
print(f'{name1:<12}{qty1:<8}{price1:<10.2f}{total1:<10.2f}') 
print(f'{name2:<12}{qty2:<8}{price2:<10.2f}{total2:<10.2f}') 
print(f'{name3:<12}{qty3:<8}{price3:<10.2f}{total3:<10.2f}') 
print('------------------------------------------') 
print(f'Grand Total : Rs. {grand_total:.2f}')