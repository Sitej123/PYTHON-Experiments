vowels = {'a', 'e', 'i', 'o', 'u','A','E','I','O','U'}
ch = input("Enter a single alphabet: ")

if ch in vowels:
    print(ch,"is a vowel.")
else:
    print(ch,"is a consonat.")