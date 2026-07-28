# ♟️ Neural Chess Bot

A full-stack, deep learning-powered chess application that evaluates board positions and plays moves using a Convolutional Neural Network (CNN). 

The bot directly "sees" the chess board state, processes positional representations, and predicts the best moves via a trained Keras/TensorFlow model hosted on a Python backend, with an interactive web UI.

---

## ✨ Features

* **🧠 Deep Learning Engine:** Uses a custom Convolutional Neural Network (CNN) built in Keras/TensorFlow to evaluate chess board positions.
* **📦 Data Processing Pipeline:** Custom scripts for PGN file parsing (`PGNfile.py`), data decompression (`Decompress.py`), and NumPy array generation (`X.npy`, `y.npy`).
* **🌐 Web Interface:** Clean UI built with EJS templates, CSS, and client-side `chessboard.js` for seamless interactive play.
* **⚡ Decoupled Architecture:** Node.js/Express web server serving the frontend, communicating with a Flask API backend (`bot_api.py`) for AI inference.

---

## 🛠️ Tech Stack

* **Frontend:** Node.js, Express, EJS, HTML5/CSS3, `chessboard.js`
* **Backend API:** Python, Flask, Gunicorn
* **Machine Learning & Data Science:** TensorFlow / Keras, NumPy, `python-chess`

---

## 📂 Project Structure

```text
neural-chess-bot/
├── public/              # Static assets (CSS, JS, client-side scripts)
├── views/               # EJS template views
├── Decompress.py        # Data decompression utility
├── PGNfile.py           # PGN game log parsing utility
├── bot_api.py           # Flask API server exposing the CNN model
├── chess_model.keras    # Pre-trained CNN model file
├── index.js             # Node.js/Express main entry point
├── model.py             # CNN architecture definition and training pipeline
├── play_bot.py          # Script for command-line interactive play/testing
├── package.json         # Node.js dependencies
└── requirements.txt     # Python dependencies
