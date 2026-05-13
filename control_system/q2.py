start = int(input("Enter start number: "))
stop = int(input("Enter last number: "))

print("enter numbers you wants to skip/enter 'stop' if you are done : ")

list =[]

while True:
    num = input()
    if num =="stop":
        break
    elif int(num) > stop or int(num) < start:
        print("number should be between start and stop")
    else:
        list.append(int(num))

print("numbers after skipping are : ")

for i in range(start,stop+1):
    if i in list:
        continue
    else:
        print(i)