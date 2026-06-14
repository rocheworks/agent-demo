const askButton = document.getElementById("askButton");

askButton.addEventListener("click", askAgent);

async function askAgent() {

    const repoPath =
        document.getElementById("repoPath").value;

    const question =
        document.getElementById("question").value;

    const responseDiv =
        document.getElementById("response");

    responseDiv.innerText =
        "Scanning repository...";

    try {

        const response = await fetch(
            "http://localhost:8000/ask",
            {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({
                    repoUrl: repoPath,
                    question: question,
                    keyword: null
                })
            }
        );

        const data = await response.json();

        if(!response.ok) {
            responseDiv.innerText = "Backend error: \n\n" + JSON.stringify(data, null, 2);
            return;
        }

        responseDiv.innerText =
            data.answer;

    }
    catch (error) {

        responseDiv.innerText =
            "Error calling backend.\n\n" +
            error;
    }
}