print("enter a number")
no = int(input())

if 0 < no <= 9:
    print("single digit no")
elif 10 <= no <= 99:
    print("double digit no")
else:
    print("number is not single or double digit")
