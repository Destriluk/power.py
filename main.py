print("***********************")
print("*****This is power*****")
print("***********************")
def ispowerof2(x):
    if  x == 0:
        return(False)
    else:
        while x % 2 == 0:
            x //= 2
        return x == 1
number = int(input("Enter the number :"))
if ispowerof2(number):
    print("The number is a power of 2")
else:
    print("the number is not a power of 2") 
        