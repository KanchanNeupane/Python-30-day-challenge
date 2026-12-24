#argparse -a,-b,-c supports and handles all the parsing? commandline part
import argparse

parser = argparse.ArgumentParser(description= "Meow like a cat")
parser.add_argument("-n",default=1, help="Number of times to meow")
args = parser.parse_args()

for _ in range(int(args.n)): #we use. to acces property like object inside arg
    print("meow")