

print("4. Prime number checking")
num = int(input("\nEnter a number to check : "))
count = 0
if num <= 1:
    count = 1
else:
    for i in range(2, (num//2) + 1):
        if num % i == 0:
            count = 1
            break
if count == 0:
    print("\n")
    print(num, "is a Prime number")
else:
    print("\n")
    print(num, "is not a Prime number")