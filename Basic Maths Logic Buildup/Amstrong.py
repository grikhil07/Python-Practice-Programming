num = input("Enter a Number : ")
sums = 0
k = len(num)
for i in num:
    sums += int(i) ** k
if sums == int(num):
    print(num," is a Amstrong number")
else:
    print(num," is Not a Amstrong number")