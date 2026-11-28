async function getGameState() {
    const response = await fetch("/game");
    const data = await response.json();

    renderBoard(data.board);
}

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
    }
}

getGameState();