import sys

'''try:
    print("hello, my name is ",sys.argv[1]) #sys.argv is a list, in 0 index there is name of the the program in index 1 we gave the name i.e david or kanchan whatev
except IndexError:
    print("too few arguments")'''
   
'''#Check for errors   
if len(sys.argv)<2:
    sys.exit("too few arguments") #sys.exit exits that then and there 
elif len(sys.argv)>2:
    sys.exit("too many arguments")
#print name tags
print("hello, my name is", sys.argv[1])'''

if len(sys.argv)<2:
    sys.exit("too few arguments")
for arg in sys.argv[1:]: # : is slice thats gonna slice me slice of the list here it starts from index 1 to the end nth means end. we can also use negative no on the end as in [1:-1] that means last value you eneter is not gonna show
    print("hello my name is", arg)