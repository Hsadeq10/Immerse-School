import os

mark = ''
grid = [
    ['','','',],
    ['','','',],
    ['','','',],
]

def print_grid():
    for row in grid:
        print(row)

def place_mark(x, y, mark):
    global turn
    if turn == 'player 1':
        mark = 'X'
    else:
        mark = 'O'
    if grid[y][x] == '':
        grid[y][x] = mark
    else:
        print('Spot taken')

def player_mark():
    global x, y
    x = int(input('Enter the column you want to place your mark in: '))
    y = int(input('Enter the row you want to place your mark in: '))

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

game_over = False
turn = 'player2'    
def swtich_turn():
    global turn
    for i in range(10):
        if turn == 'player2':
            turn = 'player1'
        else:
            turn = 'player2'
        print(turn)

print_grid()
player_mark()
place_mark(x, y, mark)
clear_screen()
print_grid()
swtich_turn()1