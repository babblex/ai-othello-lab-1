// Variabel som säkerställer att inte flera drag kan göras samtidigt
let moveIsProcessing = false;

async function getGameState() {
    const response = await fetch("/game");
    const data = await response.json();

    updateGameState(data);
}

// Skriv ut brädet och brickor. 
function renderBoard(board) {
    const cells = document.querySelectorAll(".cell");

    for (const cell of cells) {
        const row = Number(cell.dataset.row);
        const column = Number(cell.dataset.column);

        // Töm rutan innan den uppdateras
        cell.innerHTML = "";

        // Placera spelarens eller agentens bricka
        if (board[row][column] === 1) {
            cell.innerHTML = '<div class="disc human-disc"></div>';
        } else if (board[row][column] === -1) {
            cell.innerHTML = '<div class="disc agent-disc"></div>';
        }

        //Ta bort felmarkeringar när spelet uppdateras
        cell.classList.remove("invalid-move");

    }
}

// kalla på make-move router och få ut alla brickor samt bräde från backend
async function makeMove(row, column) {

        if (moveIsProcessing === true) {
        return;
    }

    moveIsProcessing = true;

    try {
        const response = await fetch("/make-move", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                row: row,
                column: column
            })
        });

        const data = await response.json();

        if (response.ok === true) {
            updateGameState(data);
        } else {
            console.log(data.error);
            showInvalidMove(row, column, data.error);
        }
    } finally {
        moveIsProcessing = false;
    }
}

//Lyssna efter användar klick
function initializeBoard() {
    const cells = document.querySelectorAll(".cell");

    for (const cell of cells) {
        cell.addEventListener("click", function() {
            const row = Number(cell.dataset.row);
            const column = Number(cell.dataset.column);

            makeMove(row, column);
        });
    }

    // Registrera klickhändelse för restart-knappen
    const restartButton = document.getElementById("restart-game");

    restartButton.addEventListener("click", function() {
        resetGame();
    });
}


//funktionen kör Reset game 
async function resetGame() {

        if (moveIsProcessing === true) {
        return;
    }

    moveIsProcessing = true;

    try {
        const response = await fetch("/reset-game", {
            method: "POST"
        });

        const data = await response.json();

        if (response.ok === true) {
            updateGameState(data);
        } else {
            console.log(data.error);
        }

    } finally {
        moveIsProcessing = false;
    }

}

// updatera spelets status
function updateGameState(data) {

    document.getElementById("error-message").textContent = "";
    
    // Uppdatera spelbrädet
      renderBoard(data.board);

    // Uppdatera spelarnas poäng
    document.getElementById("human-score-box").textContent = data.human_score;
    document.getElementById("computer-score-box").textContent = data.agent_score;

    // Uppdatera sökstatistiken
    document.getElementById("search-depth").textContent = "Search depth: " + data.search_depth;
    document.getElementById("examined-nodes").textContent = "Examined nodes: " + data.examined_nodes;

    // Kontrollera om spelet är avslutat
    if (data.game_over === true) {

        if (data.human_score > data.agent_score) {
            document.getElementById("current-turn").textContent = "Human wins!";
        } else if (data.agent_score > data.human_score) {
            document.getElementById("current-turn").textContent = "Computer wins!";
        } else {
            document.getElementById("current-turn").textContent = "It's a draw!";
        }

    } else {

        // Uppdatera aktuell spelare
        if (data.current_player === 1) {
            document.getElementById("current-turn").textContent = "Current turn: Human";
        } else {
            document.getElementById("current-turn").textContent = "Current turn: Computer";
        }
    }
}

//funktion som kollar ogiltiga drag
function showInvalidMove(row, column, errorMessage) {
    const cell = document.querySelector(
        `[data-row="${row}"][data-column="${column}"]`
    );

    cell.classList.add("invalid-move");

    document.getElementById("error-message").textContent = errorMessage;
}


initializeBoard();
getGameState();