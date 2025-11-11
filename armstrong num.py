#153 = 1^3 + 5^3 + 3^3

usernum = int(input("Enter your number: "))
length = len(str(usernum))
sum = 0
temp = usernum

while temp > 0:
    digit = temp%10
    sum = sum + digit**length
    temp //= 10

if usernum == sum:
    print("It is an Armstrong number!")
else:
    print("It's not an Armstrong number :9 ")