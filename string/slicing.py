"""
slicing
python

string[start:stop:step]
start = 0
stop = 3+1
step =1

"""

text = "my name is ashish"

print(text[0:12:1]) #my name is a

print(text[11:len(text)+1:1])  #ashish

print(text[::])  # my name is ashish

print(text[:1:-1])  # my name is ashish