// Variabel som säkerställer att inte flera drag kan göras samtidigt
let moveIsProcessing = false;


//Hämtar spelets aktuella tillstånd / startar ett nytt spel
async function getGameState() {
    const response = await fetch("/game");
    const gameData = await response.json();

    updateGameState(gameData);
}


// Skriv ut brädet och brickor. 
function renderBoard(board) {
    const cells = document.querySelectorAll(".cell");

    for (const cell of cells) {
        const row = Number(cell.dataset.row);
        const column = Number(cell.dataset.column);

        // Töm rutan innan den uppdateras så det inte blir flera brickor i en ruta
        cell.textContent = "";

        // skapa och Placera spelarens svarta bricka.
        if (board[row][column] === 1) {
            //skapa disc
            const disc = document.createElement("div");
            //lägg till classnamn
            disc.classList.add("disc", "human-disc");
            //placera disken
            cell.appendChild(disc);

        // Placera agentens vita bricka.
        } else if (board[row][column] === -1) {
            //skapa disc
            const disc = document.createElement("div");
            //lägg till classnamn
            disc.classList.add("disc", "agent-disc");
            //placera disken
            cell.appendChild(disc);
        }

        //Ta bort röd(a) felmarkering(ar) när spelet uppdateras
        cell.classList.remove("invalid-move");

    }
}

// kalla på make-move router och få ut alla brickor samt bräde från backend
async function makeMove(row, column) {

    //Kollar om agenten gör ett move isf registreras inte klick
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

//Lyssna efter användarens klick
function handleUserClicks() {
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
function updateGameState(gameData) {

    //tömmer "invalid move" texten om den finns. 
    document.getElementById("error-message").textContent = "";
    
    // Uppdatera spelbrädet
    renderBoard(gameData.board);

    // Uppdatera spelarnas poäng i <h2>
    document.getElementById("human-score-box").textContent = gameData.human_score;
    document.getElementById("computer-score-box").textContent = gameData.agent_score;

    // Uppdatera sökstatistiken
    document.getElementById("search-depth").textContent = "Search depth: " + gameData.search_depth;
    document.getElementById("examined-nodes").textContent = "Examined nodes: " + gameData.examined_nodes;

    // Kontrollera om spelet är avslutat
    if (gameData.game_over === true) {

        if (gameData.human_score > gameData.agent_score) {
            document.getElementById("current-turn").textContent = "Human wins!";
        } else if (gameData.agent_score > gameData.human_score) {
            document.getElementById("current-turn").textContent = "Agent wins!";
        } else {
            document.getElementById("current-turn").textContent = "It's a draw!";
        }

    } else {

        // Uppdatera aktuell spelare
        if (gameData.current_player === 1) {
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


handleUserClicks();
getGameState();