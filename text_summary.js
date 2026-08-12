document.getElementById("summerization-form").addEventListener("submit", async (e) => {

    e.preventDefault();

    const dialogueInput = document.getElementById("dialogue-input");
    const summaryText = document.getElementById("summery-text");
    const summaryHeading = document.getElementById("summery-heading");
    const summaryButton = document.getElementById("summary-button");
    const refreshButton = document.getElementById("refresh-button");
    const dialogue = dialogueInput.value.trim();
    if (!dialogue) return;

    summaryHeading.style.display = "none";
    summaryText.innerText = "Currently Processing...";
    summaryButton.disabled = true;
    refreshButton.style.display = "none";


    try {
        const response = await fetch("/text_summery", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                dialogue: dialogue
            })
        });
        if (!response.ok) {
            throw new Error(
                `Server error: ${response.status}`
            );
        }
        const data = await response.json();


        summaryText.innerText =
            data.summery || "No summary returned.";
        refreshButton.style.display = "block";
    } catch (err) {
        summaryText.innerText =
            `Error: ${err.message}`;
    } finally {
        summaryButton.disabled = false;
    }
});


document.getElementById("refresh-button").addEventListener("click", () => {
    const dialogueInput =
        document.getElementById("dialogue-input");
    const summaryText =
        document.getElementById("summery-text");
    const summaryHeading =
        document.getElementById("summery-heading");
    const refreshButton =
        document.getElementById("refresh-button");


    dialogueInput.value = "";
    summaryText.innerText = "";
    summaryHeading.style.display = "block";
    refreshButton.style.display = "none";
});