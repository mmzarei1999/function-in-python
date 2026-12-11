
def count_vowels(text):
    vowels = "aeiou"
    count = 0
    for alphabet in text.lower():
        if alphabet in vowels:
            count = count + 1
    return count
text = input ("enter any english word or text : ")
result = count_vowels(text)
print(" number of vowels : ", result)
