#unpacking
def f(*args, **kwargs): #args works with lists ie positionals, kwargs works with dict ie named
    print("Named:", kwargs)
    # print("Positional:",args)
    
    
# f(100,50,25)  
f(galleons=100, sickles=50, knuts=25)

