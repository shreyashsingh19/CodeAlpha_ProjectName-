async function translateText() {
    const inputText = document.getElementById("inputText").value;
    const sourceLanguage = document.getElementById("sourceLanguage").value;
    const targetLanguage = document.getElementById("targetLanguage").value;
    const result = document.getElementById("result");

    if (inputText.trim() === "") {
        result.innerText = "Please enter some text.";
        return;
    }

    if (sourceLanguage === targetLanguage) {
        result.innerText = inputText;
        return;
    }

    result.innerText = "Translating...";

    const languagePair = `${sourceLanguage}|${targetLanguage}`;

    const apiUrl =
        `https://api.mymemory.translated.net/get?q=${encodeURIComponent(inputText)}&langpair=${languagePair}`;

    try {
        const response = await fetch(apiUrl);
        const data = await response.json();

        if (data.responseData && data.responseData.translatedText) {
            result.innerText = data.responseData.translatedText;
        } else {
            result.innerText = "Translation failed.";
        }
    } catch (error) {
        console.error(error);
        result.innerText = "Something went wrong. Please try again.";
    }
}

function copyText() {
    const translatedText = document.getElementById("result").innerText;

    if (
        translatedText === "Translation will appear here..." ||
        translatedText === "Translating..."
    ) {
        alert("First translate some text.");
        return;
    }

    navigator.clipboard.writeText(translatedText);
    alert("Translation copied!");
}

function speakText() {
    const translatedText = document.getElementById("result").innerText;

    if (
        translatedText === "Translation will appear here..." ||
        translatedText === "Translating..."
    ) {
        alert("First translate some text.");
        return;
    }

    const speech = new SpeechSynthesisUtterance(translatedText);
    window.speechSynthesis.speak(speech);
}
