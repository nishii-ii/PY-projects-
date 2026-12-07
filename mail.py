email = input('Enter your email address: ')
if '@' in email: 
    print('Email contains @ symbol: Yes')
else: 
    print('Email contains @ symbol: No') 
if email.endswith('.com') or email.endswith('.in'): 
    print('Email ends with .com or .in: Yes') 
else: 
    print('Email ends with .com or .in: No') 
if '@' in email: 
    pos = email.index('@') 
    username = email[:pos] 
    domain = email[pos + 1:] 
    print('Username :', username) 
    print('Domain   :', domain) 
else: 
    print('Cannot find username and domain because @ is missing') 