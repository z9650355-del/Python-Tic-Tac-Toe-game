import random

a='1'; b='2'; c='3'; d='4'; e='5'; f='6'; g='7'; h='8'; i='9'

cells = {1:'a', 2:'b', 3:'c', 4:'d', 5:'e', 6:'f', 7:'g', 8:'h', 9:'i'}

def board_upd():
    global a, b, c, d, e, f, g, h, i
    print('')
    print(a + '|' + b + '|' + c)
    print('-----')
    print(d + '|' + e + '|' + f)
    print('-----')
    print(g + '|' + h + '|' + i)
    print('')

def chk_win():
    global a, b, c, d, e, f, g, h, i
    # Rows
    if a == b == c and a in ('X','O'): return a
    if d == e == f and d in ('X','O'): return d
    if g == h == i and g in ('X','O'): return g
    # Columns
    if a == d == g and a in ('X','O'): return a
    if b == e == h and b in ('X','O'): return b
    if c == f == i and c in ('X','O'): return c
    # Diagonals
    if a == e == i and a in ('X','O'): return a
    if c == e == g and c in ('X','O'): return c
    return None

def bot_move():
    global a, b, c, d, e, f, g, h, i
    empty = [num for num, var in cells.items() if globals()[var] not in ('X', 'O')]

    # Try to win first, then block player
    for mark in ('O', 'X'):
        for num in empty:
            globals()[cells[num]] = mark  # try the move
            if chk_win() == mark:
                if mark == 'X':  # was a block test, place O there instead
                    globals()[cells[num]] = 'O'
                return  # keep the move
            globals()[cells[num]] = str(num)  # undo the move

    # No winning or blocking move, pick randomly
    bot_choice = random.choice(empty)
    globals()[cells[bot_choice]] = 'O'

while True:
    board_upd()

    # Player's turn
    inp = int(input("Type '1' for top left, '2' for top middle, '3' for top right, and so on: "))

    if globals()[cells[inp]] in ('X', 'O'):
        print("That spot is taken! Try again.")
        continue

    globals()[cells[inp]] = 'X'

    if chk_win():
        board_upd()
        print("You win!")
        break

    # Check for draw
    empty = [num for num, var in cells.items() if globals()[var] not in ('X', 'O')]
    if not empty:
        board_upd()
        print("It's a draw!")
        break

    # Bot's turn
    print("Bot is thinking...")
    bot_move()

    if chk_win():
        board_upd()
        print("Bot wins!")
        break
