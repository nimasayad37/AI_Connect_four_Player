"""
engine.py

AI Algorithms: Implement the following functions:

- minimax
- alpha_beta_pruning
- expectimax

Each function should evaluate board states using a heuristic (see utils.py)
and return the best column to play.
"""
#rom termios import TIOCPKT_DOSTOP
import copy
def copy_(game):
    copied = ConnectFourGame(game.ROW_COUNT, game.COLUMN_COUNT)
    copied.board = game.board.copy()
    return copied

from utils import evaluate_board
from game import ConnectFourGame, PLAYER, AI
ROW_COUNT, COLUMN_COUNT = 6,6
def minimax(game, depth, maximizing_player):
    PLAYER = 3 - AI
    valid_cols = game.get_valid_locations()
    if depth == 0:
        return None, evaluate_board(game.board, AI)
    if maximizing_player:
        value = -1000000000
        best_col = None
        for col in valid_cols:
            row = game.get_next_open_row(col)
            candidate_state = copy_(game)
            candidate_state.drop_piece(row, col, AI)
            _, eval_score = minimax(candidate_state, depth - 1, False)
            if eval_score > value:
                value = eval_score
                best_col = col
        return best_col, value
    else:
        value = 1000000000
        best_col = None
        for col in valid_cols:
            row = game.get_next_open_row(col)
            candidate_state = copy_(game)
            candidate_state.drop_piece(row, col, PLAYER)
            _, eval_score = minimax(candidate_state, depth - 1, True)
            if eval_score < value:
                value = eval_score
                best_col = col
        return best_col, value

def alpha_beta_pruning(game, depth, alpha, beta, maximizing_player=True):
    PLAYER = 3 - AI
    valid_cols = game.get_valid_locations()
    if depth == 0:
        return None, evaluate_board(game.board, AI)
    if maximizing_player:
        value = -100000000
        best_col = None
        for col in valid_cols:
            row = game.get_next_open_row(col)
            candidate_state = copy_(game)
            candidate_state.drop_piece(row, col, AI)
            _, eval_score = alpha_beta_pruning(candidate_state, depth - 1, alpha, beta, False)
            if eval_score > value:
                value = eval_score
                best_col = col
            alpha = max(alpha, value)
            if alpha >= beta:
                break

        return best_col, value
    else:
        value = 10000000
        best_col = None
        for col in valid_cols:
            row = game.get_next_open_row(col)
            candidate_state = copy_(game)
            candidate_state.drop_piece(row, col, PLAYER)
            _, eval_score = alpha_beta_pruning(candidate_state, depth - 1, alpha, beta, True)
            if eval_score < value:
                value = eval_score
                best_col = col
            beta = min(beta, value)
            if alpha >= beta:
                    break
        return best_col, value

def expectimax(game, depth, maximizing_player):
    PLAYER = 3 - AI
    if depth == 0:
        return None, evaluate_board(game.board, AI)
    valid_cols = game.get_valid_locations()
    if maximizing_player:
        value = -100000000
        for col in valid_cols:
            row = game.get_next_open_row(col)
            candidate_state = copy_(game)
            candidate_state.drop_piece(row, col, AI)
            _, eval_score = expectimax(candidate_state, depth - 1, maximizing_player=False)
            if eval_score > value:
                value = eval_score
                best_col = col
        return best_col, value
    else:
        value = 0
        for col in valid_cols:
            row = game.get_next_open_row(col)
            candidate_state = copy_(game)
            candidate_state.drop_piece(row, col, PLAYER)
            _, eval_score = expectimax(candidate_state, depth - 1, maximizing_player=True)
            value += eval_score / len(valid_cols)
        return None, value
    
    """
    Expectimax algorithm for environments with randomness.

    :param game: Current game object (contains board state and methods).
    :param depth: Depth limit for recursion.
    :param maximizing_player: Boolean indicating if AI is maximizing.
    :return: Best column to play.
    """

    # TODO