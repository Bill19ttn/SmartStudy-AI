const API_URL = "http://127.0.0.1:5000";
let userAnswers = [];

fetch(`${API_URL}/quiz`)
  .then(res => res.json())
  .then(questions => {
    const quizDiv = document.getElementById("quiz");

    questions.forEach(q => {
      const div = document.createElement("div");
      div.className = "question";

      div.innerHTML = `<p><strong>${q.question}</strong></p>`;

      q.choices.forEach(choice => {
        const btn = document.createElement("button");
        btn.innerText = choice;

        btn.onclick = () => {
          userAnswers.push({
            id: q.id,
            choice: choice
          });

          div.querySelectorAll("button").forEach(b => b.disabled = true);
        };

        div.appendChild(btn);
      });

      quizDiv.appendChild(div);
    });
  });

document.getElementById("submitBtn").onclick = () => {
  fetch(`${API_URL}/submit`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ answers: userAnswers })
  })
    .then(res => res.json())
    .then(result => {
      document.getElementById("result").innerHTML = `
        <h3>Results</h3>
        <p><strong>Score:</strong> ${result.score}</p>
        <p><strong>Weak topics:</strong> ${result.weak_topics.join(", ")}</p>
        <ul>
          ${result.recommendations.map(r => `<li>${r}</li>`).join("")}
        </ul>
      `;
    });
};