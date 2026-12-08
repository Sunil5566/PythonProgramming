def find_middle(a, b, c):

    if (a > b and a < c) or (a < b and a > c):
        return a

    elif (b > a and b < c) or (b < a and b > c):
        return b

    else:
        return c


print(find_middle(15, 8, 25))  
print(find_middle(40, 10, 30)) 
print(find_middle(5, 50, 20))  