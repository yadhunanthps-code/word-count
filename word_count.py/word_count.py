def count_words(sentence):
    vowels = "aeiouAEIOU"
    num_characters = len(sentence)
    words = sentence.split()
    num_words = len(words)
    num_vowels = sum(1 for ch in sentence if ch in vowels)
    return num_characters, num_words, num_vowels

sentence = input("Enter a sentence: ")
characters, words, vowels = count_words(sentence)

print("\n--- Word Counter Result ---")
print(f"Total Characters : {characters}")
print(f"Total Words      : {words}")
print(f"Total Vowels     : {vowels}")