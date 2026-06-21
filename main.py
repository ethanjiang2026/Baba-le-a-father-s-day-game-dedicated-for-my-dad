import os
from collections import deque
import random

red = "\033[31m"
blue = "\033[34m"
default = "\033[0m"

gameAbout = False
#words
words = [random.choice(["love","nice","kind", "fond"]), 
         random.choice(["busy", "firm"]), 
         random.choice(["wise", "cool", "sage"])]
#father's day phrases
phrases = [["Baba is very loving and kind", "He always shows affection towards us <3", "His love is only one aspect of him that makes him a great dad","'Thank you for wanting to talk to me all the time. And for always buying me my favorite Legos. -Eric'"],
           ["Baba is always very busy and hardworking", "He works across the world in China throughout the whole year to provide for our family", "He makes lots of sacrifices to help us live comfortably."],
           ["Baba is very wise and knowledgeable", "He is always willing to pass down his knowldge to us", "He knows how to fix everything in the house"]
           ]
#prints out information on how to play the game
def howToPlay():
    print("Welcome to Baba-le!")
    print("There are three levels")
    evaluateInput()
    if gameAbout:
        print("\nGet to 'Baba' in as few steps as possible")
        print("Each word must be one letter different from the last:")
        print(" " * 3 + "B" + blue + "A" + default + "RN")
        print(" " * 3 + "B" + blue + "O" + default + "RN")
        print("Each level has a different starting word")

    input("\nPress ENTER to start the game...")
#bfs to search for the smallest amount of words to use
def find_solution(start_word: str, target_word: str):
    start_word = start_word.upper()
    target_word = target_word.upper()

    visited = set()

    initial_path = [start_word]
    queue = deque([initial_path])
    visited.add(start_word)

    while len(queue) > 0:
        current_path = queue.popleft()
        current_word = current_path[-1]

        if current_word == target_word:
            return current_path
        
        for next_word in findValidWords(current_word):
            if next_word not in visited:
                visited.add(next_word)

                next_path = list(current_path)
                next_path.append(next_word)
                queue.append(next_path)

#creating a list of valid words for the bfs algorithm to use
def findValidWords(word: str) -> set:
    alpha = "abcdefghijklmnopqrstuvwxyz"
    possible_words = []
    for i, c in enumerate(word):
        for ch in alpha:
            if c != ch:
                possible_words.append((word[:i] + ch + word[i + 1:]).upper())

    valid_words = set()
    for j in possible_words:
        if checkExistence(j):
            valid_words.add(j)

    return valid_words
#printing out the bfs path
def drawPath(path: list):
    if not path:
        print("No solution path found in the dictionary.")
        return
    
    print("Here is a possible answer: ", end="")
    for i, word in enumerate(path):
        if i != len(path) - 1:
            print(word, end=" -> ")

        else:
            print(word)
#make sure the input is valid
def evaluateInput():
    global gameAbout

    playerInput = str(input("Do you want to learn how to play the game? (yes/no): "))
    playerInput = playerInput.upper()

    valid = (playerInput == "YES") or (playerInput == "NO")
    while (not valid):
        playerInput = str(input("Please enter a valid input (yes/no). Do you want to learn how to play the game?: "))
        playerInput = playerInput.upper()
        valid = (playerInput == "YES") or (playerInput == "NO")

    if (playerInput == "YES"):
        gameAbout = True
    else:
        gameAbout = False

#player move
def getInput(past_word: str, used: list):
    numGuesses = 0

    while True:
        displayWords(used)     

        current_word = input("\n").strip().upper()
        valid4 = (len(current_word) == 4)
        validE = checkExistence(current_word)
        valid1 = checkOneDiff(current_word, past_word, valid4)
        seenBefore = checkSeenBefore(current_word, used)

        if (valid4 and validE and valid1 and not seenBefore):
            numGuesses += 1
        
        if (not valid4):
            print("Make sure your word is 4 letters long.")
            input("Press ENTER if you understand")
            continue

        if (not validE):
            print("Make sure your word is a real word.")
            input("Press ENTER if you understand")
            continue
        
        if (not valid1):
            print("Make sure your word is different by only one letter")
            input("Press ENTER if you understand")
            continue

        if seenBefore:
            print("You have just used this word")
            input("Press ENTER if you understand")
            continue

        used.append(current_word)
        past_word = current_word

        if current_word == "BABA":
            displayWords(used)
            break
    
    return numGuesses
#function for running each level
def level(level: int):
    used = []
    past_word = words[level].strip().upper()
    used.append(past_word)
    numGuesses = getInput(past_word, used)

    print()
    print(f"Congrats! You solved this part of the puzzle in {numGuesses} guesses!")
    print(blue + "Please wait a moment for the algorithm to provide for you a certain path..." + default)
    solution = find_solution(words[level].strip(), "Baba")
    drawPath(solution)
    print()
    printPhrase(phrases[level])
    print()
    input("Press ENTER if you are ready to move on to the next level!")


#printing out the phrase for father's day
def printPhrase(phrase: list):
    for i in range(len(phrase)):
        print(phrase[i])
#displaying the words in the game: coloring correct letters
def displayWords(used: list):
    os.system("clear")
    for i in used:
        for j in range(len(i)):
            if i[j] == "BABA"[j]:
                print(red + i[j] + default, end="")

            else:
                print(i[j], end="")
        print()
#check if the previous word is the same as the current word
def checkSeenBefore(word: str, used: list):
    if len(used) > 0:
        if used[-1] == word:
            return True
        
    return False
#make sure the word exists within the text file
def checkExistence(word: str) -> bool:
    script_dir = os.path.dirname(os.path.abspath(__file__))
    file_path = os.path.join(script_dir, "words.txt")

    with open(file_path, "r", encoding="utf-8") as file:
        for line in file:
            if line.strip().replace("\r", "").upper() == word.upper():
                return True
            
    return False
#make sure the word is different by only one letter
def checkOneDiff(curr: str, past: str, check: bool):
    count = 0
    if check:
        for i in range(4):
            if curr[i] == past[i]:
                count += 1

        if count >= 3:
            return True
        
    return False
#congratulate user for win
def congratulate():
    os.system("clear")
    print("Congrats! You have beaten Baba-le!")
    print("\nHappy Fathers day, Baba!")
    print("We can't wait to see you in China!")
    print("\nSincerely,")
    print(" "*3 + "Your beloved family")

#main code
def main():
    while True:
        os.system("clear")
        howToPlay()
        break

    os.system("clear")

    level(0)
    level(1)
    level(2)

    congratulate()

if __name__ == "__main__":
    main()