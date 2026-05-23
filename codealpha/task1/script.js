const inputText = document.getElementById("inputText");
const outputText = document.getElementById("outputText");
const loading = document.getElementById("loading");
const errorBox = document.getElementById("error");


// Translate Function
async function translateText(){

  const text = inputText.value.trim();

  const sourceLang =
    document.getElementById("sourceLang").value;

  const targetLang =
    document.getElementById("targetLang").value;

  errorBox.style.display = "none";

  // Empty input validation
  if(text === ""){
    showError("Please enter text to translate.");
    return;
  }

  loading.style.display = "block";

  outputText.innerHTML = "";

  try{

    // Free Translation API
    const response = await fetch(
      `https://api.mymemory.translated.net/get?q=${encodeURIComponent(text)}&langpair=${sourceLang}|${targetLang}`
    );

    const data = await response.json();

    if(data.responseData){

      outputText.innerHTML =
        data.responseData.translatedText;

    }else{

      showError("Translation failed.");

    }

  }
  catch(error){

    showError("API Error. Please try again.");

  }

  loading.style.display = "none";

}


// Copy Function
function copyText(){

  const text = outputText.innerText;

  if(
    text === "" ||
    text === "Your translated text will appear here..."
  ){
    showError("Nothing to copy.");
    return;
  }

  navigator.clipboard.writeText(text);

  alert("Translated text copied!");
}


// Text To Speech
function speakText(){

  const text = outputText.innerText;

  if(
    text === "" ||
    text === "Your translated text will appear here..."
  ){
    showError("Nothing to speak.");
    return;
  }

  const speech = new SpeechSynthesisUtterance(text);

  const targetLang =
    document.getElementById("targetLang").value;

  speech.lang = targetLang;

  window.speechSynthesis.speak(speech);

}


// Clear Fields
function clearFields(){

  inputText.value = "";

  outputText.innerHTML =
    "Your translated text will appear here...";

  errorBox.style.display = "none";

}


// Error Function
function showError(message){

  errorBox.style.display = "block";

  errorBox.innerText = message;

}