# This program compare two functions 

#define my functions 
def greater_than(x,y):
    if x>y:
        return True
    else:
        return False 
    
#variables 
a=2
b=3

#results
result =greater_than(a,b)
print("The statement " + str(a) + " is greater than " + str(b) + " is " + str(result))

#Test 2 
print("test 2")
a=10
b=6

#results 
result=greater_than(a,b)
print("The statement " + str(a) + " is greater than " + str(b) + " is " + str(result))
