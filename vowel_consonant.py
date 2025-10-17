# Count Words Starting with Vowel and Consonant

sentence = "Apple is good but Mango is better"
words = sentence.split()

vowels = ['a', 'e', 'i', 'o', 'u']
vowel_count = 0
consonant_count = 0

for w in words:
    first = w[0].lower()
    if first in vowels:
        vowel_count += 1
    else:
        consonant_count += 1

print("\nStarts with Vowel =", vowel_count)
print("Starts with Consonant =", consonant_count)