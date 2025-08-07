import os
import time
import random

mode = input('Enter 1 to play against a computer, or 2 to play against a player: ')
while mode not in ['1', '2']:
    mode = input("Please enter 1 or 2: ")

mark = ''
grid = [
    ['','','',],
    ['','','',],
    ['','','',],
]

def print_grid():
    for row in grid:
        print(row)

def place_mark(x, y):
    global turn, mark
    if turn == 'player1':
        mark = 'X'
    else:
        mark = 'O'
    if grid[y][x] == '':
        grid[y][x] = mark
        return True
    else:
        print('Spot taken')
        time.sleep(1.5)
        return False

def player_mark():
    global x, y
    while True:
        try:
            x = int(input('Enter the column you want to place your mark in: '))
            y = int(input('Enter the row you want to place your mark in: '))
            if 0 <= x <= 2 and 0 <= y <= 2:
                break
            else:
                print('Enter a number between 0-2')
        except ValueError:
            print('Enter a number between 0-2')
def clear_screen():
  """
  AI GENERATED CODE
  """
  # For Windows
  if os.name == 'nt':
    os.system('cls')
  # For macOS and Linux (os.name is 'posix')
  else:
    os.system('clear')


def check_win():
    for row in grid:
        if row == [mark, mark, mark]:
            return True
    for col in range(3):
        if grid[0][col] == grid[1][col] == grid[2][col] == mark:
            return True 
    if grid[0][0] == grid[1][1] == grid[2][2] == mark:
        return True
    if grid[0][2] == grid[1][1] == grid[2][0] == mark:
        return True
    return False

def check_draw():
    for row in grid:
        if '' in row:
            return False
    return True


def bot():
    empty_mark = []
    for x in range(3):
        for y in range(3):
            if grid[y][x] == '':
                empty_mark.append((x, y))
    if len(empty_mark) > 0:
        return random.choice(empty_mark)

game_over = False
turn = 'player1'    
def switch_turn():
    global turn
    if turn == 'player2':
        turn = 'player1'
    else:
        turn = 'player2'
while True:  
    clear_screen()
    print_grid()
    if turn == 'player1':
        if mode == '1':
            x, y = bot()
            time.sleep(1)
        else:
            player_mark()
    else:   
        player_mark()
    place_mark(x, y)
    if check_win():
        clear_screen()
        print_grid()
        if turn == 'player1':
            print('Player 1 wins!')
        else:
            print('Player 2 wins!')
        break
    elif check_draw():
        print('Its a draw!')
        break
    switch_turn()