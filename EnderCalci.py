import os
FILE_HISTORY = "history.txt"


def showHistory():
    file = open(FILE_HISTORY, "r")
    lines = file.readlines()
    if(len(lines) == 0):
        print("No History found!")
    else:
        for line in reversed(lines):
            print(line.strip())
    file.close()
    
def clearHistory():
    file = open(FILE_HISTORY, "w")
    file.close()
    print("History cleared!!")

def saveToHistory(equation, result):
    file = open(FILE_HISTORY, "a")
    file.write(equation + " = " + str(result) + "\n")
    file.close()
    
def calculator(userInput):
    operation = userInput.split()
    if(len(operation) == 3):
        print("Invalid Inputs! Use format: Number Operator Number (e.g.: 1 + 1)")
        
    num = float(operation[0])
    op = operation[1]
    num2 = float(operation[2])
    
    if op == "+":
        res = num + num2
    elif op == "-":
        res = num - num2
    elif op == "*":
        res = num * num2
    elif op == "/":
        if num2 == 0:
            print("A number cant be divided by 0!")
            return
        res = num / num2
    else:
        print("Invalid Operator, use only: + - * /")
        
        
    if int(res) == res:
        res = int(res)
    
    print("Result: " ,res )
    saveToHistory(userInput, res)
    
def main():
    print("------******Simple EnderCalci Calculator******------")
    while True:
        userInput = input("Perform Operations (+ - * /) or command : 'history', 'clear' or 'exit'!").strip().lower()
        
        if userInput == "history":
            showHistory()
        elif userInput == "clear":
            clearHistory()
        elif userInput == "exit":
            print("Thanks for using EnderCalci, Goodbye")
            break
        else:
            calculator(userInput)

main()