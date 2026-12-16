def check_win(board):
    return board[0] == board[1] == board[2] != ' ' or board[3] == board[4] == board[5] != ' ' or board[6] == board[7] == board[8] != ' ' or board[0] == board[3] == board[6] != ' ' or board[1] == board[4] == board[7] != ' ' or board[2] == board[5] == board[8] != ' ' or board[0] == board[4] == board[8] != ' ' or board[6] == board[4] == board[2] != ' '

import random
import os
import time

winning_board_states = {}

swap_players = {'X': 'O', 'O': 'X'}

def get_hella_board_states(count):
    for k in range(count):
        player = 'X'
        board = [' ']*9
        for i in range(9):
            place = random.choice(tuple(i for i in range(9) if board[i] == ' '))
            board[place] = player
            if check_win(board):
                winning_board_states[tuple(board)] =  player
                break
            player = swap_players[player]
            
        if k % 100000 == 0:
            print(len(winning_board_states), k)

get_hella_board_states(100000)
print(len(winning_board_states))

def check_always_win(board, winner, player):
    original_board = tuple(board)
    for i in range(9):
        board = list(original_board)
        if board[i] == ' ':
            board[i] = player
            # bad code which essentially says if you're not the winner and anywhere you place you lose, its a winning position
            # but if i'm the winner and there's one spot i can place to win, it's a winning position
            if player == winner:
                if winning_board_states.get(tuple(board)) == winner:
                    return True
            else:
                if winning_board_states.get(tuple(board)) != winner:
                    return False
            """
                another optimization (bad code)
                if winning_board_states.get(tuple(board)) == (player == winner):
                    return player == winner
            """
    # did not return, can be optimized to return player != winner (bad code)
    if player == winner:
        return False
    else:
        return True

for i in range(9):
    for board in tuple(winning_board_states.keys()):
        winner = winning_board_states[board]
        #this is the player who just played not who will play next
        player = ('O', 'X')[board.count('X')-board.count('O')]
        new_board = list(board)
        #remove the current player from the board (go 1 turn back)
        for i in range(9):
            if new_board[i] == player:
                new_board[i] = ' '
                if tuple(new_board) not in winning_board_states and check_always_win(new_board, winner, player):
                    winning_board_states[tuple(new_board)] = winner
                new_board[i] = player


print(len(winning_board_states))

for i in winning_board_states:
    if i.count(' ') == 7:
        print(i, winning_board_states[i])

print(len(winning_board_states))

def get_best_move(board, player):
    winning_moves = []
    good_moves = []
    #is there a move to win ?
    for i in range(9):
        new_board = list(board)
        if new_board[i] == ' ':
            new_board[i] = player
            if winning_board_states.get(tuple(new_board)) == player:
                winning_moves.append(i)
    #is there a move to not let opponent win) ?
    for i in range(9):
        new_board = list(board)
        if new_board[i] == ' ':
            new_board[i] = player
            if winning_board_states.get(tuple(new_board)) != swap_players[player]:
                good_moves.append(i)
    if winning_moves != []:
        return random.choice(winning_moves)
    if good_moves != []:
        return random.choice(good_moves)

def check_it_works(count):
    for k in range(count):
        board = [' ']*9
        random_player = random.choice(['X', 'O'])
        player = 'X'
        #9 moves
        for i in range(9):
            if player == random_player:
                place = random.choice(tuple(i for i in range(9) if board[i] == ' '))
                board[place] = player
            else:
                place = get_best_move(board, player)
                board[place] = player
            if check_win(board):
                #the random player won (bad)
                if player == random_player:
                    return False
                #we won (good, end the game and start over)
                else:
                    break
            player = swap_players[player]
    return True

print(check_it_works(10000))

bot_player = 'X'

def get_player_input():
    while True:
        try:
            x = int(input("place at: "))
            if not (1 <= x <= 9):
                print("1 to 9 fool")
                continue
            x -= 1
            if board[x] != ' ':
                print("that square is taken loser")
                continue
            return x
        except Exception:
            continue

def print_board(board):
    os.system('cls' if os.name == 'nt' else 'clear')
    print("play against bot (unbeatable)")
    for x in range(0, 9, 3):
        print(' | '.join(board[x:x+3]))
    
while True:
    bot_player = swap_players[bot_player]
    board = [' ']*9
    player = 'X'
    for i in range(9):
        print_board(board)
        if player == bot_player:
            place = get_best_move(board, player)
            board[place] = player
        else:
            place = get_player_input()
            board[place] = player
        print_board(board)
        if check_win(board):
            print(f"{player} won!")
            time.sleep(1)
            break
        player = swap_players[player]
    #no break
    else:
        print("ended in draw :c")
        time.sleep(1)