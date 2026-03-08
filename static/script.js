// Function to handle communication with FastAPI
async function sendToBackend(action) {
    const inputField = document.getElementById('jsonInput');
    const outputField = document.getElementById('jsonOutput');
    const errorAlert = document.getElementById('errorAlert');

    // Show loading state
    outputField.innerText = "Processing your JSON...";
    errorAlert.classList.add('hidden');

    try {
        const response = await fetch(`/${action}`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ data: inputField.value })
        });

        const data = await response.json();

        if (response.ok) {
            // Display formatted JSON
            outputField.innerText = data.result;
        } else {
            // Display error from Python
            throw new Error(data.detail);
        }
    } catch (error) {
        outputField.innerText = "";
        errorAlert.innerText = "❌ " + error.message;
        errorAlert.classList.remove('hidden');
    }
}

// Helper: Copy result to clipboard
function copyResult() {
    const text = document.getElementById('jsonOutput').innerText;
    if (!text) return;
    
    navigator.clipboard.writeText(text);
    alert("Copied! Now you can paste it anywhere.");
}

// Helper: Clear input field
function clearInput() {
    document.getElementById('jsonInput').value = "";
    document.getElementById('jsonOutput').innerText = "";
    document.getElementById('errorAlert').classList.add('hidden');
}