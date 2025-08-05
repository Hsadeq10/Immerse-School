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
    if turn == 'player1':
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


game_over = False
turn = 'player1'    
def switch_turn():
    global turn
    if turn == 'player2':
        turn = 'player1'
    else:
        turn = 'player2'
while game_over == False:    
    clear_screen()
    print_grid()
    player_mark()
    place_mark(x, y, mark)
    check_win()
    if check_win == 'X':
            print('Player 1 wins!')
            break
    elif check_win == 'O':
        print('Player 2 wins!')
        break
    switch_turn()