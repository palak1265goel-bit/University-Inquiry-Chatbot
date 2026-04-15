async function sendMessage() {
    const inputField = document.getElementById("user-input");
    const responseBox = document.getElementById("response-box");

    const userMessage = inputField.value;

    if (!userMessage.trim()) {
        responseBox.innerHTML = "<div class='reply error'>Please type a question.</div>";
        return;
    }

    responseBox.innerHTML = "<div class='reply loading'>Processing...</div>";

    const res = await fetch("/get", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({ message: userMessage })
    });

    const data = await res.json();

    responseBox.innerHTML = `<div class="reply">${data.reply}</div>`;
}