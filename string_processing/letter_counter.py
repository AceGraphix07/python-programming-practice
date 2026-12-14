def count_letters(text):
    letter_count = {}

    for letter in text:
        letter_count[letter] = letter_count.get(letter, 0) + 1

    return letter_count


# Testing
text = "programming"
print(count_letters(text))
()