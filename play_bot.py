import chess
import numpy as np
import tensorflow as tf

# STEP 1 — Load trained model
model = tf.keras.models.load_model("chess_model.keras")


# STEP 2 — Convert board to neural network input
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


# STEP 3 — Convert prediction index to chess move
def index_to_move(index):

    from_square = index // 64
    to_square = index % 64

    return chess.Move(from_square, to_square)


# STEP 4 — Bot move function
def get_bot_move(board):

    board_input = board_to_matrix(board)
    board_input = np.expand_dims(board_input, axis=0)

    prediction = model.predict(board_input, verbose=0)[0]

    ranked_moves = np.argsort(prediction)[::-1]

    for idx in ranked_moves:

        move = index_to_move(idx)

        if move in board.legal_moves:
            return move


# STEP 5 — Game loop
board = chess.Board()

print("Chess AI Ready!")
print("You play WHITE")
print("Enter moves like: e2e4")

while not board.is_game_over():

    print("\nCurrent Board:")
    print(board)

    if board.turn == chess.WHITE:

        move = input("Your move: ")

        try:
            move_obj = chess.Move.from_uci(move)

            if move_obj in board.legal_moves:
                board.push(move_obj)
            else:
                print("Illegal move")
                continue

        except:
            print("Invalid move format")
            continue

    else:

        print("Bot thinking...")

        bot_move = get_bot_move(board)

        print("Bot move:", bot_move)

        board.push(bot_move)


print("\nGame Over")
print("Result:", board.result())