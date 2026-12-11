'''
x= float(input("Whats x? "))
y= float(input("Whats y? "))
z =round( x/y ,2)
print(z)'''
#by definin the function we can solve the simple problems
def main():
    x= int(input("whats x?"))
    y=int(input("whats y?"))
    print("x squared is", square(x))
    
def square(n):
    return pow(n, 2)   

main()