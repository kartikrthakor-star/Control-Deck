
const toast = document.getElementById("toast");
let toastTimer;

function showToast(message) {
    toast.textContent = message;
    toast.classList.add("show");

    clearTimeout(toastTimer);

    toastTimer = setTimeout(() => {
        toast.classList.remove("show");
    }, 2000);
}

// Button actions
document.querySelectorAll(".deck-button").forEach(button => {
    button.addEventListener("click", async () => {
        const action = button.dataset.action;

        const supportedActions = [
            "discord",
            "spotify",
            "brave",
            "steam",
            "previous",
            "playpause",
            "next",
            "mute",
            "volumeUp",
            "volumeDown",
            "cs2",
            "gta",
            "warzone",
            "youtube",
            "reddit",
            "faceit",
            "gmail"
        ];

        if (!supportedActions.includes(action)) {
            showToast("COMING SOON");
            return;
        }

        showToast("EXECUTING " + action.toUpperCase() + "...");

        try {
            const response = await fetch("/action", {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({ action })
            });

            const result = await response.json();

            if (!response.ok) {
                throw new Error(result.detail || "Action failed");
            }

            showToast(action.toUpperCase() + " SUCCESS");

        } catch (error) {
            showToast("ERROR: " + error.message);
        }
    });
});

// PC connection status
async function checkConnection() {
    const dot = document.querySelector(".dot");
    const text = document.getElementById("connectionText");

    try {
        const response = await fetch("/status");

        if (!response.ok) {
            throw new Error("Server unavailable");
        }

        dot.classList.add("online");
        text.textContent = "PC ONLINE";

    } catch {
        dot.classList.remove("online");
        text.textContent = "PC OFFLINE";
    }
}

checkConnection();
setInterval(checkConnection, 5000);