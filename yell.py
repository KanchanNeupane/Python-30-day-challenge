def main():
    yell("This", "is","CS50")
    
def yell(*words):
    # uppercased = map(str.upper, words) #map iterates over each of those words and does upper over each of those word and prints
    uppercased = [word.upper() for word in words] #list comprehension
    print(*uppercased) #unpacked
    
if __name__ =="__main__":
    main()