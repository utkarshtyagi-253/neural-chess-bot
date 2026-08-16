const express = require('express');
const FLASK_API_URL = process.env.FLASK_API_URL || 'http://localhost:5000';
const { Server } = require('socket.io');
const http = require("http");
const { Chess } = require("chess.js");
const path = require('path');
const axios = require("axios");
const app = express();
const server = http.createServer(app);
const io = new Server(server);

const chess = new Chess();

let players = {};
let currentPlayer = "W";

app.set("view engine","ejs");
app.use(express.static(path.join(__dirname,"public")));

app.get("/",(req,res)=>{
    res.render("index",{title:"Welcome to chess game"});
});

io.on("connection", function(uniquesocket) {
    console.log("Connected");

   if(!players.white){
    players.white = uniquesocket.id;
    uniquesocket.emit("playerRole","w");
   }
   else if(!players.black){
    players.black = uniquesocket.id;
    uniquesocket.emit("playerRole","b");
   }
   else{
    uniquesocket.emit("spectatorRole");
   }

   uniquesocket.on("disconnect",()=>{
    if(uniquesocket.id == players.white){
        delete players.white;
    }
    else if(uniquesocket.id == players.black){
        delete players.black;
    }
   });

  uniquesocket.on("move", async (move)=>{
     try{

        if(chess.turn() == 'w' && uniquesocket.id !== players.white){
            return;
        }

        if(chess.turn() == 'b' && uniquesocket.id !== players.black){
            return;
        }

        const result = chess.move(move);

        if(result){

    currentPlayer = chess.turn();

    io.emit("move",move);
    io.emit("boardState",chess.fen());

    // BOT MOVE
    if(chess.turn() === 'b'){  

        try{

            const response = await axios.post(`${FLASK_API_URL}/bot_move`, {
                fen: chess.fen()
            });

            const botMove = response.data.move;

            chess.move(botMove);

            io.emit("move",botMove);
            io.emit("boardState",chess.fen());

        }
        catch(err){
            console.log("Bot error",err);
        }

    }
}
        else{
            console.log("Invalid move:",move);
            uniquesocket.emit("invalidMove",move);
        }
     }
     catch(err){
        console.log(err);
        uniquesocket.emit("invalidMove",move);
     }
   });

});

const PORT = process.env.PORT || 3000;
server.listen(PORT, () => {
    console.log(`Listening on port ${PORT}`);
});
