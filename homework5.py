words= input("Enter a sentence: ")
def count_of_vowels(text):
    vowels = "aeiouAEIOU"
    count = 0
    
    for vowel in text:
        if vowel in vowels:
            count += 1
            
    return count
print (count_of_vowels(words))