async function playMove(move) {
    try {
        const response = await fetch("/move", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ move })
        });

        const data = await response.json();

        // Handle game already over
        if (data.message) {
            document.getElementById("output").innerHTML =
                `<strong>${data.message}</strong><br>
                 Final Score → You: ${data.state.user_score} | Bot: ${data.state.bot_score}`;
            return;
        }

        // Handle invalid move
        if (data.error) {
            document.getElementById("output").innerHTML =
                `<strong>Invalid move:</strong> ${data.error}<br>
                 Round wasted.`;
            return;
        }

        // Normal round output
        const state = data.state;

        let html = `
            <h3>Round ${data.round}</h3>
            <p><strong>You played:</strong> ${data.user_move}</p>
            <p><strong>Bot played:</strong> ${data.bot_move}</p>
            <p><strong>Winner:</strong> ${data.winner}</p>
            <hr>
            <p><strong>Score</strong> → You: ${state.user_score} | Bot: ${state.bot_score}</p>
        `;

        if (state.game_over) {
            let finalResult = "It's a draw 🤝";
            if (state.user_score > state.bot_score) finalResult = "You win 🎉";
            if (state.bot_score > state.user_score) finalResult = "Bot wins 🤖";

            html += `
                <hr>
                <h3>Game Over</h3>
                <p><strong>${finalResult}</strong></p>
            `;
        }

        document.getElementById("output").innerHTML = html;

    } catch (err) {
        document.getElementById("output").innerText =
            "Error communicating with backend";
    }
}

async function resetGame() {
    try {
        const response = await fetch("/reset", { method: "POST" });
        const data = await response.json();

        document.getElementById("output").innerHTML =
            `<strong>${data.message}</strong><br>
             New game started.`;

    } catch (err) {
        document.getElementById("output").innerText =
            "Error resetting game";
    }
}
