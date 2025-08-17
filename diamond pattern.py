def get_letters():
    return [chr(i) for i in range (ord('A'), ord('Z') + 1)]

letters = get_letters()
n = len(letters)

for i in range (n, 0, - 1):
    for j in range(i):
        print( letters [j], end="")
    print (" " * (2*(n-i)), end="")
    for j in range ( i - 1, - 1, - 1):
        print (letters[j], end="")
    print()

for i in range (2, n + 1):
    for j in range(i):
        print( letters [j], end="")
    print (" " * (2*(n-i)), end="")
    for j in range ( i - 1, - 1, - 1):
        print (letters[j], end="")
    print()