import string
paragraph = input("Enter a paragraph: ")
words = paragraph.split()
frequency = {}
for word in words:
    word = word.strip(string.punctuation)

    if word in frequency:
        frequency[word] += 1
    else:
        frequency[word] = 1
print("\nWord Frequency:")
for word, count in frequency.items():
    print(word + ":", count)