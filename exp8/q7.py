def vowel_count(str):
    count=0
    list=["a","e","i","o","u"]
    for al in list:
        if al in str.lower():
            count+=1
        
    return count

str1=input("Enter a string:")
print(f"{vowel_count(str1)} vowel is present in the string")
