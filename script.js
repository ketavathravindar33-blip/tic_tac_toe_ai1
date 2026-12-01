const cells = document.querySelectorAll(".cell");
const statusText = document.getElementById("status");
const restartButton = document.getElementById("restart");

let board = [
    [" ", " ", " "],
    [" ", " ", " "],
    [" ", " ", " "]
];

let gameOver = false;


// Display board
function displayBoard() {

    cells.forEach((cell, index) => {

        let row = Math.floor(index / 3);
        let col = index % 3;

        cell.textContent =
            board[row][col] === " " ? "" : board[row][col];

        cell.disabled =
            board[row][col] !== " " || gameOver;

    });
}


// Check winner
function checkWinner() {

    const winningPositions = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8],
        [0, 3, 6], [1, 4, 7], [2, 5, 8],
        [0, 4, 8], [2, 4, 6]
    ];

    for (let positions of winningPositions) {

        const values = positions.map(index =>
            board[Math.floor(index / 3)][index % 3]
        );

        if (values[0] !== " " &&
            values[0] === values[1] &&
            values[1] === values[2]) {

            return values[0];
        }
    }

    return null;
}


// Check draw
function checkDraw() {

    return board.flat().every(cell => cell !== " ");
}


// Human move
async function humanMove(index) {

    if (gameOver) return;

    let row = Math.floor(index / 3);
    let col = index % 3;

    if (board[row][col] !== " ") return;

    // Human plays O
    board[row][col] = "O";

    displayBoard();

    if (checkWinner() === "O") {

        statusText.textContent = "You Win!";
        gameOver = true;
        displayBoard();
        return;
    }

    if (checkDraw()) {

        statusText.textContent = "Game Draw!";
        gameOver = true;
        displayBoard();
        return;
    }

    statusText.textContent = "AI is thinking...";

    try {

        // Send board to Python backend
        const response = await fetch(
            "https://tic-tac-toe-ai-backend.onrender.com/api/move",
            {
                method: "POST",

                headers: {
                    "Content-Type": "application/json"
                },

                body: JSON.stringify({
                    board: board
                })
            }
        );

        if (!response.ok) {
            throw new Error("Backend request failed");
        }

        const data = await response.json();

        // Receive updated board from Python
        board = data.board;

        if (checkWinner() === "X") {

            statusText.textContent = "AI Wins!";
            gameOver = true;

        }

        else if (checkDraw()) {

            statusText.textContent = "Game Draw!";
            gameOver = true;

        }

        else {

            statusText.textContent = "Your turn!";

        }

        displayBoard();

    }

    catch (error) {

        statusText.textContent = "Backend connection failed!";

        console.error(error);

    }
}


// Click event
cells.forEach(cell => {

    cell.addEventListener("click", () => {

        humanMove(Number(cell.dataset.index));

    });

});


// Restart game
restartButton.addEventListener("click", () => {

    board = [
        [" ", " ", " "],
        [" ", " ", " "],
        [" ", " ", " "]
    ];

    gameOver = false;

    statusText.textContent = "Your turn!";

    displayBoard();

});


// Initial display
displayBoard();