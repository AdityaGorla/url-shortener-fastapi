async function shorten() {
    const url = document.getElementById("urlInput").value;
    const resultDiv = document.getElementById("result");
    const button = document.querySelector("button");

    if (!url) {
        alert("Please enter a URL");
        return;
    }

    button.disabled = true;
    button.textContent = "Shortening...";

    try {
        const response = await fetch("/shorten", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ url })
        });

        const data = await response.json();

        resultDiv.innerHTML = `
            <div style="margin-top: 20px;">
                <p>Your short link is ready:</p>
                <input type="text" value="${data.short_url}" readonly style="background: #f1f5f9; cursor: pointer;">
                <button class="copy-btn" onclick="copyToClipboard('${data.short_url}')">Copy to Clipboard</button>
            </div>
        `;
    } catch (error) {
        resultDiv.innerHTML = `<p style="color: #ef4444; font-weight: 500;">Error: Could not shorten URL.</p>`;
    } finally {
        button.disabled = false;
        button.textContent = "Shorten Link";
    }
}

function copyToClipboard(text) {
    navigator.clipboard.writeText(text).then(() => {
        alert("Copied successfully!");
    });
}
