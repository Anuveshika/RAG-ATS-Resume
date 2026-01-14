const API_BASE = "http://localhost:8000";

async function runATS() {
  const jd = document.getElementById("jd").value;
  const resume = document.getElementById("resume").files[0];

  if (!jd || !resume) {
    alert("Please provide job description and resume");
    return;
  }

  const fd = new FormData();
  fd.append("jd", jd);
  fd.append("resume", resume);

  document.getElementById("score").innerText = "Analyzing...";

  try {
    const res = await fetch(`${API_BASE}/analyze`, {
      method: "POST",
      body: fd
    });

    if (!res.ok) {
      throw new Error("Backend returned error");
    }

    const data = await res.json();

    /* ===== ATS SCORE ===== */
    document.getElementById("score").innerText =
      `Final ATS Score: ${data.score.overall_score}%`;

    document.getElementById("keyword").innerText =
      `Matched Keywords:\n${data.score.matched_keywords.join(", ")}`;

    document.getElementById("semantic").innerText =
      "Semantic Match: (next phase)";

    document.getElementById("experience").innerText =
      "Experience Fit: (next phase)";

    document.getElementById("sections").innerText =
      "Section Coverage: (next phase)";

    /* ===== RAG REWRITE ===== */
    const rewriteDiv = document.getElementById("rewrite");
    rewriteDiv.innerHTML = "";

    data.rewrite.rewritten_bullets.forEach(b => {
      const div = document.createElement("div");
      div.className = "bullet";
      div.innerHTML = `
        <b>Before:</b> ${b.before}<br/>
        <b>After:</b> ${b.after}<br/>
        <i>RAG Context used</i>
      `;
      rewriteDiv.appendChild(div);
    });

  } catch (err) {
    console.error("JS error:", err);
    alert("Frontend error — check browser console");
  }
}
