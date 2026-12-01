def is_palindrome(text):
    text = text.lower()
    letter_list = []
    for letter in text:
        if letter.isalnum():
            letter_list.append(letter)
    text = "".join(letter_list)

    temp = text[::-1]
    return temp == text

def count_vowels(text):
    count = 0
    text = text.lower()
    for letter in text:
        if letter in "aeiou":
            count += 1
    return count

def main():
    sample = "No 'x' in Nixon"
    if is_palindrome(sample):
        print("text is a palindrome")
    else:
        print("text is not a palindrome")

if __name__ == "__main__":
    main()
