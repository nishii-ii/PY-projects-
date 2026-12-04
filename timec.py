seconds = int(input('Enter time in seconds: ')) 
hours = seconds // 3600 
rest = seconds % 3600 
minutes = rest // 60 
sec = rest % 60 
print(seconds, 'seconds =', hours, 'hours,', minutes, 'minutes,', sec, 'seconds')