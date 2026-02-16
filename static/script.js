function addRow() {
    let div = document.createElement("div");
    div.className = "row";

    div.innerHTML = `
        <input name="name" placeholder="Subject Name" required>
        <input name="chapters" type="number" placeholder="Chapters" required>
        <input name="difficulty" type="number" min="1" max="5" placeholder="Difficulty" required>
    `;

    document.getElementById("subjects").appendChild(div);
}
