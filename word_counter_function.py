def count_words(sentence):
    words = sentence.split()
    return len(words)

sentence = input("Type a sentence: ")
count = count_words(sentence)
print("Word count:", count)