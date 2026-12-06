def is_palindrome(text):
    left = 0
    right = len(text) - 1

    while left < right:
        if text[left] != text[right]:
            print("Not")
        left +=1
        right -=1
    print("Palindrome")
print(is_palindrome("madam"))    