const socket = io();
const chess = new Chess();

const boardElement = document.querySelector(".chessboard");

let draggedPiece = null;
let sourceSquare = null;
let playerRole = null;



function getPieceUnicode(piece){

const pieces = {

w:{
p:"♙",
r:"♖",
n:"♘",
b:"♗",
q:"♕",
k:"♔"
},

b:{
p:"♟",
r:"♜",
n:"♞",
b:"♝",
q:"♛",
k:"♚"
}

};

return pieces[piece.color][piece.type];
}



function renderBoard(){

const board = chess.board();

boardElement.innerHTML = "";

board.forEach((row,rowindex)=>{

row.forEach((square,columnindex)=>{

const squareElement = document.createElement("div");

squareElement.classList.add(
"square",
(rowindex+columnindex)%2===0 ? "light" : "dark"
);

squareElement.dataset.row = rowindex;
squareElement.dataset.col = columnindex;



if(square){

const pieceElement = document.createElement("span");

pieceElement.classList.add("piece");

pieceElement.innerText = getPieceUnicode(square);

pieceElement.draggable = true;



pieceElement.addEventListener("dragstart",()=>{

if(playerRole && playerRole !== square.color){
return;
}

draggedPiece = pieceElement;

sourceSquare = {
row:rowindex,
col:columnindex
};

});

squareElement.appendChild(pieceElement);

}



squareElement.addEventListener("dragover",(e)=>{
e.preventDefault();
});



squareElement.addEventListener("drop",()=>{

if(draggedPiece){

const target = {
row:rowindex,
col:columnindex
};

handleMove(sourceSquare,target);

}

});



boardElement.appendChild(squareElement);

});

});

}



function handleMove(source,target){

const move = {

from:String.fromCharCode(97+source.col)+(8-source.row),

to:String.fromCharCode(97+target.col)+(8-target.row),

promotion:"q"

};

socket.emit("move",move);

}



function checkGameStatus(){

if(chess.in_checkmate()){

const winner = chess.turn() === "w" ? "Black" : "White";

setTimeout(()=>{
alert(winner + " wins by Checkmate!");
},100);

return;
}



if(chess.in_stalemate()){

setTimeout(()=>{
alert("Draw by Stalemate!");
},100);

return;
}



if(chess.in_threefold_repetition()){

setTimeout(()=>{
alert("Draw by Threefold Repetition!");
},100);

return;
}



if(chess.insufficient_material()){

setTimeout(()=>{
alert("Draw by Insufficient Material!");
},100);

return;
}



if(chess.in_draw()){

setTimeout(()=>{
alert("Game Draw!");
},100);

return;
}

}



socket.on("boardState",(fen)=>{

chess.load(fen);

renderBoard();

checkGameStatus();

});



socket.on("move",(move)=>{

chess.move(move);

renderBoard();

checkGameStatus();

});



socket.on("invalidMove",()=>{

alert("Invalid move");

});



socket.on("playerRole",(role)=>{

playerRole = role;

console.log("Player role:",role);

});



socket.on("spectatorRole",()=>{

playerRole = null;

console.log("Spectator mode");

});



renderBoard();