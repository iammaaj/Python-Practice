# 21_vowel_words.py
# Given words = ['apple', 'ball', 'orange', 'cat', 'umbrella'], use list comprehension to create a list containing only words that start with a vowel.


words = ['apple', 'ball', 'orange', 'cat', 'umbrella']

print([word for word in words if word[0] in 'aeiou'])