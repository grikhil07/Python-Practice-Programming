num = int(input("Enter a Number : "))
prime = 0
for i in range(2, num // 2 + 1):
    if num % i == 0: 
        prime += 1
        break
if prime > 0:
    print(num, "is not a Prime")
else:
    print(num, "is a Prime")
