"""
multiple conditions combine - boolean true/false


and - all condition must be true>True
or - atleast one condition True
not - single operand, reverse
"""

age =20
isstudent = True
print(age>18 and isstudent)
print(age>25 and isstudent)
print(not isstudent)

a=10
b=20
print(a>5 and b>10)
print(a<1 or b==20)
print(not(a==10))