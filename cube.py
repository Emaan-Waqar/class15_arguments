#Define function to calculate cube
def cube(num):
    return num*num*num

#define a function hich will execute  cibe function if the number user entered is divisible by 3
def byThree(num):
    if num %3==0:
        return cube(num)
    else:
        return False
#display result
print(byThree(9))
print(byThree(4))