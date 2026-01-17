txt = input("enter a word or num")
b = ''.join(format(ord(char), '08b') for char in txt)
print(b)