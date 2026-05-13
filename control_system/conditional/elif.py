age = int(input('enter your age = '))
if age >=18 and age < 101:
    print("eligible to vote")

elif age<=0:
    print("invalid  age")

elif age >=101:
    print('greater than 101')

else:
    print('error occured')