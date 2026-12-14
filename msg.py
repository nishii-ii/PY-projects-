text = input('Enter a text message: ')
characters = len(text)
words = len(text.split())
spaces = 0
vowels = 0
digits = 0
for ch in text:
    if ch == ' ':
        spaces = spaces + 1
    if ch.lower() in 'aeiou':
        vowels = vowels + 1
    if ch.isdigit():
        digits = digits + 1
print('Total characters :', characters)
print('Total words :', words)
print('Number of spaces :', spaces)
print('Number of vowels :', vowels)
print('Number of digits :', digits)