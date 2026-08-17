const textInput = document.getElementById("textInput");
const wordCount = document.getElementById("wordCount");
const charCount = document.getElementById("charCount");
const result = document.getElementById("result");
const suggestionList = document.getElementById("suggestionList");
const status = document.getElementById("status");
const changeCount = document.getElementById("changeCount");


// Live word and character count
textInput.addEventListener("input", function () {

    const text = textInput.value.trim();

    const words = text
        ? text.split(/\s+/).length
        : 0;

    wordCount.textContent = words;
    charCount.textContent = textInput.value.length;
});


// Autocorrect
async function autocorrectText() {

    const text = textInput.value.trim();

    if (!text) {
        alert("Please enter some text first.");
        return;
    }

    status.textContent = "Correcting...";

    try {

        const response = await fetch("/autocorrect", {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                text: text
            })
        });

        const data = await response.json();

        result.textContent = data.corrected;

        changeCount.textContent =
            `${data.count} correction${data.count !== 1 ? "s" : ""}`;

        showCorrections(data.changes);

        status.textContent = "Completed ✓";

    } catch (error) {

        console.error(error);

        status.textContent = "Error";

        result.textContent =
            "Something went wrong. Please try again.";
    }
}


// Display corrections
function showCorrections(changes) {

    suggestionList.innerHTML = "";

    if (changes.length === 0) {

        suggestionList.innerHTML =
            `<p class="empty">No spelling mistakes found ✓</p>`;

        return;
    }

    changes.forEach(item => {

        const div = document.createElement("div");

        div.className = "correction";

        div.innerHTML = `
            <span class="wrong">${item.original}</span>
            →
            <span class="correct">${item.corrected}</span>
        `;

        suggestionList.appendChild(div);
    });
}


// Clear everything
function clearText() {

    textInput.value = "";

    wordCount.textContent = "0";
    charCount.textContent = "0";

    result.textContent =
        "Your corrected text will appear here...";

    suggestionList.innerHTML =
        `<p class="empty">No corrections yet.</p>`;

    changeCount.textContent = "0 corrections";

    status.textContent = "Ready";
}