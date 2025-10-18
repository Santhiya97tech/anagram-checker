import re
def is_anagram(word1, word2):
    word1=re.sub(r'[^a-zA-Z0-9]','',word1.lower())
    word2=re.sub(r'[^a-zA-Z0-9]','',word2.lower())
    return sorted(word1)==sorted(word2)
word1=input("Enter first word: ")
word2=input("Enter the second: ")
if is_anagram(word1,word2):
    print("The words are anagrams!")
else:
    print("The words are not anagrams.")
