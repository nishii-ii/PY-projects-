inr = float(input('Enter amount in INR: ')) 
usd_rate = float(input('Enter 1 USD = how many INR: ')) 
eur_rate = float(input('Enter 1 Euro = how many INR: ')) 
gbp_rate = float(input('Enter 1 Pound = how many INR: ')) 
usd = inr / usd_rate 
eur = inr / eur_rate 
gbp = inr / gbp_rate 
print() 
print('Amount in INR    : Rs.', inr) 
print('Amount in USD    : $', round(usd, 2)) 
print('Amount in Euro   : EUR', round(eur, 2)) 
print('Amount in Pounds : GBP', round(gbp, 2))