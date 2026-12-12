// Curated opening lines. Each entry holds algebraic notation, origin and destination.
const lines = {
  italian: {
    note: "White develops the bishop to c4, aiming at f7 while preparing to castle.",
    moves: [["e4","e2","e4"], ["e5","e7","e5"], ["Nf3","g1","f3"], ["Nc6","b8","c6"], ["Bc4","f1","c4"]],
  },
  queens: {
    note: "White offers the c-pawn to draw Black’s d-pawn away from the center. Here Black declines and supports d5 with e6.",
    moves: [["d4","d2","d4"], ["d5","d7","d5"], ["c4","c2","c4"], ["e6","e7","e6"], ["Nc3","b1","c3"]],
  },
  sicilian: {
    note: "Black challenges the center from the flank. Watch the c-pawn trade for White’s d-pawn in the Open Sicilian.",
    moves: [["e4","e2","e4"], ["c5","c7","c5"], ["Nf3","g1","f3"], ["d6","d7","d6"], ["d4","d2","d4"], ["cxd4","c5","d4"], ["Nxd4","f3","d4"]],
  },
};

const byId = id => document.getElementById(id);
const study = document.querySelector(".study");
const board = study.querySelector(".board-frame");
const squares = [...board.querySelectorAll("[data-square]")];
const starting = new Map(squares.map(square => [
  square.dataset.square, square.querySelector(".piece")?.cloneNode(true),
]));
const opening = byId("opening");
let ply = 0;

function showPosition(index) {
  const {moves} = lines[opening.value];
  ply = Math.max(0, Math.min(index, moves.length));
  const position = new Map(starting);
  for (const [, from, to] of moves.slice(0, ply)) {
    position.set(to, position.get(from));
    position.delete(from);
  }
  const last = moves[ply - 1];
  for (const square of squares) {
    const name = square.dataset.square;
    square.querySelector(".piece")?.remove();
    const piece = position.get(name);
    if (piece) square.append(piece.cloneNode(true));
    square.classList.toggle("last-move", Boolean(last && last.slice(1).includes(name)));
  }
  const turn = ply % 2 ? "Black" : "White";
  const caption = last ? Math.ceil(ply / 2) + (ply % 2 ? "." : "…") + last[0] : "Starting position";
  byId("move-status").textContent = caption + " · " + turn + " to move";
  board.setAttribute("aria-label", opening.selectedOptions[0].text + ", " + byId("move-status").textContent + ", White at the bottom");
  byId("prev").disabled = ply === 0;
  byId("next").disabled = ply === moves.length;
  for (const button of byId("score").querySelectorAll("button")) {
    button.setAttribute("aria-current", Number(button.dataset.ply) === ply ? "step" : "false");
  }
}

function selectOpening() {
  const {moves, note} = lines[opening.value];
  byId("opening-note").textContent = note;
  const score = byId("score");
  score.replaceChildren();
  moves.forEach(([notation], i) => {
    if (i % 2 === 0) score.append(document.createElement("li"));
    const button = document.createElement("button");
    button.type = "button";
    button.textContent = notation;
    button.dataset.ply = i + 1;
    button.setAttribute("aria-label", "Move " + (1 + Math.floor(i / 2)) + ", " + (i % 2 ? "Black " : "White ") + notation);
    button.addEventListener("click", () => showPosition(i + 1));
    score.lastElementChild.append(button);
  });
  showPosition(0);
}

function applySettings() {
  board.dataset.palette = byId("palette").value;
  board.classList.toggle("hide-coordinates", !byId("coordinates").checked);
}
try {
  const saved = JSON.parse(localStorage.getItem("chess-club.board") || "{}");
  if (["graphite","sage","walnut"].includes(saved.palette)) byId("palette").value = saved.palette;
  byId("coordinates").checked = saved.coordinates !== false;
} catch { /* Browser storage is optional. */ }
applySettings();
byId("settings").addEventListener("change", () => {
  applySettings();
  try {
    localStorage.setItem("chess-club.board", JSON.stringify({
      palette: byId("palette").value, coordinates: byId("coordinates").checked,
    }));
  } catch { /* The choices still apply for this visit. */ }
});
opening.addEventListener("change", selectOpening);
byId("prev").addEventListener("click", () => showPosition(ply - 1));
byId("next").addEventListener("click", () => showPosition(ply + 1));
byId("focus").addEventListener("click", () => {
  const focused = study.classList.toggle("focused");
  byId("focus").setAttribute("aria-pressed", String(focused));
});
selectOpening();
opening.disabled = false;
byId("focus").hidden = false;
byId("settings").hidden = false;
study.querySelector(".transport").hidden = false;
