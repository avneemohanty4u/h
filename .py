start = int(input("Enter beginning of range: "))
end = int(input("Enter end of range: "))
even_squares = []
odd_squares = []
for num in range(start, end + 1):
    sq = num ** 2
    if sq % 2 == 0:
        even_squares.append(sq)
    else:
        odd_squares.append(sq)
print("Even Square Values:", even_squares)
print("Odd Square Values:", odd_squares)
