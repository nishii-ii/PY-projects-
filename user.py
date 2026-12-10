first = input('Enter first name: ')
last = input('Enter last name: ')
year = input('Enter birth year: ')
username = first[:3].lower() + last[:3].lower() + year
print('Your username is:', username)