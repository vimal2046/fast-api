#Variables & datatpyes

a = 1 #int
b = "test" #str
c = True #bool
d = False #bool

# list, tuple, set, dict

sample_list = [1,2,3,"vimal",True, False]

sample_tuple = (1,2,3,4)

sample_set = [1,2,3,"vimal"]

sample_dict = {1:"vimal",2:"chandar","vimal":123}

# Loops

for i in range(100):
    print(i)

i = 12
while 1>i:
    print(i)

# functions

def vimal_funtion(data:int):
    print(data)

vimal_funtion(12)

# basic input/output

res = input("please enter an number")
print (res)


#Block 3

def process_numbers(numbers: list):
    sums = sum(numbers)
    minimum = min(numbers)
    maximum = max(numbers)
    res = f"the sum =  {sums}, min value = {minimum} and the max = {maximum}"
    return res
    
    

numbers = [1,2,3,4,5,6,7,8,9]

results = process_numbers(numbers)
print(results)



results = process_numbers(numbers)


names = ["Alice", "Bob", "Ankit", "John"]

def name_validator(names: list):
    for name in names:
        if name.lower().startswith("a"):
            print(name)