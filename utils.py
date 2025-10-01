import numpy as np
from game import PLAYER, AI


def evaluate_board(board, piece):
    score = 0
    opp = 3 - piece
    def four(four):
        num_of_piece = four.count(piece)
        num_of_opp = four.count(opp)
        num_of_emp = four.count(0)
        if num_of_piece == 4:
            return 5000
        elif num_of_piece == 3:
            if num_of_opp == 1:
                return 0
            else:
                return 80
        elif num_of_piece == 2:
            if num_of_opp == 0:
                return 15
            elif num_of_opp == 1:
                return 0
            else:
                return 0
        elif num_of_piece == 1:
            if num_of_opp == 3:
                return 0
            elif num_of_opp == 2:
                return 0
            elif num_of_opp == 1:
                return 0
            else:
                return 7
        else:
            if num_of_opp == 0:
                return 0
            elif num_of_opp == 1:
                return -7
            elif num_of_opp == 2:
                return -15
            elif num_of_opp == 3:
                return -80
            else:
                return -5000
    rows, cols = board.shape[0], board.shape[1]
    for row in range(rows):
        for col in range(cols - 3):
            f = [board[row, col + i] for i in range(4)]
            score += four(f)
    for col in range(cols):
        for row in range(rows - 3):
            f = [board[row + i, col] for i in range(4)]
            score += four(f)
    for row in range(rows - 3):
        for col in range(cols - 3):
            f = [board[row + i, col + i] for i in range(4)]
            score += four(f)
        for col in range(3, cols):
            f = [board[row + i, col - i] for i in range(4)]
            score += four(f)
    return score

