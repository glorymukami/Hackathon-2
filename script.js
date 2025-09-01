async function generateFlashcards() {
  const notes = document.getElementById("notes").value;

  const response = await fetch("http://127.0.0.1:5000/generate", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ notes })
  });

  const data = await response.json();
  displayFlashcards(data);
}

function displayFlashcards(cards) {
  const container = document.getElementById("flashcards");
  container.innerHTML = "";

  cards.forEach(card => {
    const div = document.createElement("div");
    div.className = "card";
    div.innerHTML = `
      <div class="inner-card">
        <div class="front">${card.q}</div>
        <div class="back">${card.a}</div>
      </div>
    `;
    container.appendChild(div);
  });
}
