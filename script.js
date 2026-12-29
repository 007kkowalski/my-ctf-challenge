const EXPECTED_HASHES = {
  flag_1_comments: "ce2fd05c280c123543736008ef7b1f051b822a9d05147ce02269952208c9d2c7",
  flag_2_base64: "c4422375ca810bdab9b691eb311c530bc002e93a11a4ecc87ef0dccebcf361a9",
  flag_3_console: "566dc7d368730e60f9b8014ee5e366c7cc695d35172653d56727d9a2a1fb5c6e",
};

// Clue 3: Console leak
console.log(
  "%c[MY-CTF] DevTools Clue: CTF{devtools_console_ftw}",
  "color: #3fb950; font-weight: bold;"
);

async function sha256(text) {
  const data = new TextEncoder().encode(text);
  const hashBuffer = await crypto.subtle.digest("SHA-256", data);
  return Array.from(new Uint8Array(hashBuffer))
    .map((b) => b.toString(16).padStart(2, "0"))
    .join("");
}

document.querySelectorAll(".challenge").forEach((card) => {
  const flagId = card.dataset.flag;
  const input = card.querySelector("input");
  const button = card.querySelector("button");
  const status = card.querySelector(".status");

  const checkFlag = async () => {
    const guess = input.value.trim();
    if (!guess) {
      status.textContent = "[-] Enter a flag first.";
      status.className = "status err";
      return;
    }

    const digest = await sha256(guess);
    if (digest === EXPECTED_HASHES[flagId]) {
      status.textContent = "[+] Correct! Flag verified.";
      status.className = "status ok";
    } else {
      status.textContent = "[-] Incorrect flag. Try again.";
      status.className = "status err";
    }
  };

  button.addEventListener("click", checkFlag);
  input.addEventListener("keydown", (e) => {
    if (e.key === "Enter") checkFlag();
  });
});