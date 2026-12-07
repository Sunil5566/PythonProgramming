frequency = {}

def first_non_repeating(text):

    for i in text:
        if i in frequency:
            frequency[i] += 1
        else:
            frequency[i] = 1

    for i in text:
        if frequency[i] == 1:
            print("First non-repeating character:", i)
            break
    else:
        print("No single character found")


first_non_repeating("aabbcdd")