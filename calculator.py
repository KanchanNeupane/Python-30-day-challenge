'''
x= float(input("Whats x? "))
y= float(input("Whats y? "))
z =round( x/y ,2)
print(z)'''
#by definin the function we can solve the simple problems
def main():
    x= (input("whats x?"))
    print("x squared is", square(x))
    
def square(n):
    return n*n

if __name__=="__main__":
     main()