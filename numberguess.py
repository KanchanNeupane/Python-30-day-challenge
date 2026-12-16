import random
import cowsay

#initialising the random number and guesses as 0
def main():
    secret = random.randint(1,5)
    guesses = 0
    max_guesses = 7
    cowsay.cow("What is the number? ")
    
   #guess increases as the guess of user increases until they get true value  
    while guesses < max_guesses:
        guess = get_guess("> ")
        guesses += 1

        if guess > secret:
            cowsay.cow("TOO HIGH!")
        elif guess< secret:
            cowsay.cow("TOO LOW!!")
        else:
            cowsay.cow(f"BINGOOO! You got it in {guesses} guesses.")
            break
        #if the guess >=max_guesses it shows the number
    else:
        cowsay.cow(f"Out of guesses:( The number was {secret}")
    
# if the number the user passed in the prompt("what is the number?") is not a whole number is a integer or a string then it does error handling    
def get_guess(prompt):
        while True:
            try:
                return(int(input(prompt)))
            except ValueError:
                cowsay.cow("Please Enter The Whole Number..!")
                

    
if __name__=="__main__":
    main()                
        
    