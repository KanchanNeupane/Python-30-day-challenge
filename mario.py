'''def main():
     print_column(3)
     print_row(4)
     
def print_row(width):
    print("?" *width)
    
     
def print_column(height):
     print("#\n" *height, end="")
     
main()'''

def main():
    print_square(3)
    
def print_square(size):
    #for each row in square
    for i in range(size):
        #for each brick in row
        for j in  range(size):
            
            #print brick
            print("#", end="")
        print() #end of the row we got a new line so we need print( ) for printing blank new line afetr a line ends it works as \n
        
main()