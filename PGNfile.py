import chess
import chess.pgn
import numpy as np

INPUT_PGN = "games.pgn"
MAX_GAMES = 200000

X = []
y = []

def board_to_matrix(board):
    matrix = np.zeros((8, 8, 12), dtype=np.int8)

    for square, piece in board.piece_map().items():
        row = square // 8
        col = square % 8

        index = piece.piece_type - 1

        if piece.color == chess.BLACK:
            index += 6

        matrix[row][col][index] = 1

    return matrix


def move_to_index(move):
    return move.from_square * 64 + move.to_square


with open(INPUT_PGN) as pgn:

    game_count = 0

    while game_count < MAX_GAMES:

        game = chess.pgn.read_game(pgn)

        if game is None:
            break

        board = game.board()

        for move in game.mainline_moves():

            X.append(board_to_matrix(board))
            y.append(move_to_index(move))

            board.push(move)

        game_count += 1

        if game_count % 1000 == 0:
            print(f"Processed {game_count} games")


print("Converting to numpy arrays...")

X = np.array(X)
y = np.array(y)

np.save("X.npy", X)
np.save("y.npy", y)

print("Dataset saved!")