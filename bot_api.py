import os
from flask import Flask, request, jsonify
from flask_cors import CORS
import chess
import numpy as np
import tensorflow as tf

app = Flask(__name__)
CORS(app)  # Allow cross-origin requests from the Node.js frontend

model = tf.keras.models.load_model("chess_model.keras")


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


def index_to_move(index):
    from_square = index // 64
    to_square = index % 64
    return chess.Move(from_square, to_square)


def get_bot_move(board):
    input_board = board_to_matrix(board)
    input_board = np.expand_dims(input_board, axis=0)

    prediction = model.predict(input_board, verbose=0)[0]

    ranked_moves = np.argsort(prediction)[::-1]

    for idx in ranked_moves:
        move = index_to_move(idx)

        if move in board.legal_moves:
            return move.uci()

    # fallback: return first legal move
    return list(board.legal_moves)[0].uci()


@app.route("/bot_move", methods=["POST"])
def bot_move():
    fen = request.json["fen"]
    board = chess.Board(fen)
    move = get_bot_move(board)
    return jsonify({"move": move})


@app.route("/")
def home():
    return "Chess AI Bot API Running ♟️"


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)