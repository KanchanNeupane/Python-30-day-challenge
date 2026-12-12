#using loop for making a cat meow multiple times

'''i = 0
    while i < 3:
      print("meow")
      i += 1 # this is exact as i = i+1
'''
# here range is used to specificing the range of the value you want to go the loop to execute
'''for _ in range(3): 
     print("meow")'''

''' print("meow\n" *3, end="")'''

# it is saying  for positive integer only
'''while True: 
    num =int(input("Whats num? "))
    if num > 0:  
        break'''
    
'''for _ in range(num):
    print("meow")'''
    
#by making function    
def main():
    num = get_num()
    meow(num)
    
def get_num():
    while True:
        n= int(input("whats n?"))
        if n > 0:
            return n
    
def meow(n):
    for _ in range (n):
        print("meow")
        
main()        
