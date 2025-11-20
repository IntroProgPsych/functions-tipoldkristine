# Write a function text_length(s) that returns how many characters the text has.
# Ask the user for a word and print its length.

# Write your code here:

word = input("Enter a word: ")
def text_length(s):
    return len(s)
print("The length of the word is:", text_length(word))
