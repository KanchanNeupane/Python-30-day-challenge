def main():
 x = int(input("whats x?"))
 if iseven(x):
     print("it is an even number")
 else:
     print("Odd")
     
def iseven(n):
    #we can write this way or
    #return True if n % 2 == 0 else False:
    
    #this way
    return n % 2 == 0 
main()        