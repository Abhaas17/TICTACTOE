tic_tac_toe = [
    ["1", "2","3"],
    ["4", "5","6"],
    ["7", "8", "9"]
] #Each number represents it's respective position
tic_tac_toe_values = [
    [9,9,9],
    [9,9,9],
    [9,9,9]
] #Initially these all are set to 9(represents that this place has not been chosen till now)
#0 represents that the place currently has "O" whereas #1 represents that the place currently has "X"
def printTICTACTOE():
    for row in tic_tac_toe:
        for col in row:
            print("|" + col + "|", end = "")
        print("")
def check_completion():
    flag = 1
    for row in range(3):
        for col in range(3):
            if (tic_tac_toe_values[row][col] == 9):
                flag = 0
    if(flag):
        return 1
    else:
        for values in range(3):
            if (rows[values] == 3 or rows[values] == 0 or columns[values] == 3 or columns[values] == 0 or diagonals[values] == 3 or diagonals[values] == 0):
                return 1
        return 0
def computer_move():
    if (input_given and not check_completion()):
        print("\nComputer plays!")
        for i in range(3):
            if (rows[i] == 11 or rows[i] == 9):
                for j in range(3):
                    if (tic_tac_toe_values[i][j] == 9):
                        tic_tac_toe[i][j] = "O"
                        tic_tac_toe_values[i][j] = 0
                        printTICTACTOE()
                        return
        for i in range(3):
            if (columns[i] == 11 or columns[i] == 9):
                for j in range(3):
                    if (tic_tac_toe_values[j][i] == 9):
                        tic_tac_toe[j][i] = "O"   
                        tic_tac_toe_values[j][i] = 0 
                        printTICTACTOE()    
                        return  
        if (diagonals[0] == 11 or diagonals[0] == 9):
            for j in range(3):
                if (tic_tac_toe_values[j][j] == 9):
                    tic_tac_toe[j][j] = "O"
                    tic_tac_toe_values[j][j] = 0
                    printTICTACTOE()
                    return
        if (diagonals[1] == 11 or diagonals[1] == 9):
            for j in range(3):
                if (tic_tac_toe_values[j][2 - j] == 9):
                    tic_tac_toe[j][2 - j] = "O"
                    tic_tac_toe_values[j][2- j] = 0
                    printTICTACTOE()
                    return
        for i in range(3):
            for j in range(3):
                if (tic_tac_toe_values[i][j] == 9):
                    tic_tac_toe[i][j] = "O"
                    tic_tac_toe_values[i][j] = 0
                    printTICTACTOE()
                    return
def calculations():
    rows = [0,0,0]
    columns = [0,0,0]
    diagonals = [0,0,-10] #initialised 3 values for now even though only 2 diagonals are there, will help later in code
    for value in range(3):
        rows[value] = tic_tac_toe_values[value][0] + tic_tac_toe_values[value][1] + tic_tac_toe_values[value][2]
        columns[value] = tic_tac_toe_values[0][value] + tic_tac_toe_values[1][value] + tic_tac_toe_values[2][value]
        diagonals[0] = diagonals[0] + tic_tac_toe_values[value][value]
        diagonals[1] = diagonals[1] + tic_tac_toe_values[value][2 - value]
    return rows, columns, diagonals
def print_winner():
    for i in range(3):       
        if (rows[i] == 3):
            print("You win!")
            return
        if (columns[i] == 3):
            print("You win!") 
            return   
    if (diagonals[0] == 3):
        print("You win!")   
        return 
    if (diagonals[1] == 3 ):
        print("You win!")
        return
    for i in range(3):       
        if (rows[i] == 0):
            print("Computer wins!")
            return
        if (columns[i] == 0):
            print("Computer wins!")  
            return  
    if (diagonals[0] == 0):
        print("Computer wins!")  
        return    
    if (diagonals[1] == 0):
        print("Computer wins!")
        return
    print("Draw!")     
    return
print("TIC TAC TOE")
printTICTACTOE()
tic_tac_toe = [
    [" ", " "," "],
    [" ", " "," "],
    [" ", " ", " "]
]
flag = 1
while(flag):
    place = input("Where do you want to place X? ")
    if(place == "1"):
        if(tic_tac_toe_values[0][0] == 9):
            tic_tac_toe[0][0] = "X"
            printTICTACTOE()
            tic_tac_toe_values[0][0] = 1
            input_given = 1
        else:
            print("This place has already been chosen")
            input_given = 0
            continue
    if(place == "2"):
        if(tic_tac_toe_values[0][1] == 9):
            tic_tac_toe[0][1] = "X"
            printTICTACTOE()
            tic_tac_toe_values[0][1] = 1
            input_given = 1
        else:
            print("This place has already been chosen")
            input_given = 0
            continue
    if(place == "3"):
        if(tic_tac_toe_values[0][2] == 9):
            tic_tac_toe[0][2] = "X"
            printTICTACTOE()
            tic_tac_toe_values[0][2] = 1
            input_given = 1
        else:
            print("This place has already been chosen")
            input_given = 0
            continue
    if(place == "4"):
        if(tic_tac_toe_values[1][0] == 9):
            tic_tac_toe[1][0] = "X"
            printTICTACTOE()
            tic_tac_toe_values[1][0] = 1
            input_given = 1
        else:
            print("This place has already been chosen")
            input_given = 0
            continue
    if(place == "5"):
        if(tic_tac_toe_values[1][1] == 9):
            tic_tac_toe[1][1] = "X"
            printTICTACTOE()
            tic_tac_toe_values[1][1] = 1
            input_given = 1
        else:
            print("This place has already been chosen")
            input_given = 0
            continue
    if(place == "6"):
        if(tic_tac_toe_values[1][2] == 9):
            tic_tac_toe[1][2] = "X"
            printTICTACTOE()
            tic_tac_toe_values[1][2] = 1
            input_given = 1
        else:
            print("This place has already been chosen")
            input_given = 0
            continue
    if(place == "7"):
        if(tic_tac_toe_values[2][0] == 9):
            tic_tac_toe[2][0] = "X"
            printTICTACTOE()
            tic_tac_toe_values[2][0] = 1
            input_given = 1
        else:
            print("This place has already been chosen")
            input_given = 0
            continue
    if(place == "8"):
        if(tic_tac_toe_values[2][1] == 9):
            tic_tac_toe[2][1] = "X"
            printTICTACTOE()
            tic_tac_toe_values[2][1] = 1
            input_given = 1
        else:
            print("This place has already been chosen")
            input_given = 0
            continue
    if(place == "9"):
        if(tic_tac_toe_values[2][2] == 9):
            tic_tac_toe[2][2] = "X"
            printTICTACTOE()
            tic_tac_toe_values[2][2] = 1
            input_given = 1
        else:
            print("This place has already been chosen")
            input_given = 0
            continue
    rows, columns, diagonals = calculations()
    computer_move()
    rows, columns, diagonals = calculations()
    if (check_completion()):
        flag = 0
    
print_winner()