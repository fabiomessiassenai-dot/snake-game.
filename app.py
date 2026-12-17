import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Marques Linda | Snake",
    page_icon="💖",
    layout="centered",
)

st.markdown(
    """
    <style>
        .block-container {
            padding-top: 1.5rem;
            padding-bottom: 1rem;
            max-width: 680px;
        }
        .stApp {
            background: radial-gradient(circle at top, #2d1230 0%, #140817 100%);
        }
    </style>
    """,
    unsafe_allow_html=True,
)

game_html = """
<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no" />
<style>
    * {
        box-sizing: border-box;
        margin: 0;
        padding: 0;
        font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Arial, sans-serif;
        user-select: none;
        -webkit-user-select: none;
    }
    body {
        background: transparent;
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: center;
        overflow: hidden;
        padding: 8px;
        color: #fff;
    }
    .title-banner {
        font-size: 32px;
        font-weight: 800;
        letter-spacing: 1px;
        margin-bottom: 10px;
        text-transform: lowercase;
        background: linear-gradient(90deg, #ff7eb3, #ff2e88, #ffb3d9);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        filter: drop-shadow(0 2px 10px rgba(255, 46, 136, 0.45));
    }
    .game-container {
        width: 100%;
        max-width: 540px;
        border-radius: 16px;
        overflow: hidden;
        box-shadow: 0 12px 35px rgba(255, 46, 136, 0.25), 0 0 0 1px rgba(255, 126, 179, 0.3);
        background: #1f0e24;
    }
    .header-bar {
        display: flex;
        align-items: center;
        justify-content: space-between;
        background: #2b1332;
        padding: 12px 20px;
        border-bottom: 1px solid rgba(255, 126, 179, 0.2);
    }
    .scores {
        display: flex;
        align-items: center;
        gap: 24px;
        font-size: 19px;
        font-weight: 700;
    }
    .score-item {
        display: flex;
        align-items: center;
        gap: 8px;
        color: #ffe4f0;
    }
    .score-icon {
        font-size: 20px;
        line-height: 1;
    }
    .sound-btn {
        background: rgba(255, 126, 179, 0.12);
        border: 1px solid rgba(255, 126, 179, 0.25);
        font-size: 18px;
        cursor: pointer;
        color: #ffd1e6;
        padding: 5px 9px;
        border-radius: 8px;
        transition: background 0.2s;
    }
    .sound-btn:hover {
        background: rgba(255, 126, 179, 0.25);
    }
    .board-wrapper {
        position: relative;
        width: 100%;
        aspect-ratio: 17 / 15;
        background: #1a0b1e;
        padding: 12px;
        touch-action: none;
    }
    canvas {
        display: block;
        width: 100%;
        height: 100%;
        outline: none;
        border-radius: 10px;
        border: 1px solid rgba(255, 126, 179, 0.18);
    }
    .overlay {
        position: absolute;
        inset: 12px;
        background: rgba(20, 8, 23, 0.78);
        border-radius: 10px;
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: center;
        gap: 16px;
        text-align: center;
        backdrop-filter: blur(4px);
    }
    .overlay.hidden {
        display: none;
    }
    .overlay h2 {
        font-size: 28px;
        font-weight: 800;
        color: #ff99c8;
    }
    .overlay-scores {
        display: flex;
        gap: 28px;
        background: rgba(255, 46, 136, 0.16);
        border: 1px solid rgba(255, 126, 179, 0.35);
        padding: 12px 26px;
        border-radius: 12px;
    }
    .overlay-score-box {
        display: flex;
        flex-direction: column;
        align-items: center;
        gap: 4px;
        font-size: 22px;
        font-weight: 700;
        color: #fff;
    }
    .btn-play {
        background: linear-gradient(135deg, #ff4da6, #ff1a75);
        color: #ffffff;
        border: none;
        padding: 12px 32px;
        font-size: 17px;
        font-weight: 700;
        border-radius: 999px;
        cursor: pointer;
        box-shadow: 0 6px 18px rgba(255, 26, 117, 0.4);
        transition: transform 0.12s, box-shadow 0.2s;
    }
    .btn-play:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 22px rgba(255, 26, 117, 0.55);
    }
    .btn-play:active {
        transform: translateY(1px);
    }
    .hint {
        font-size: 13px;
        color: #f3c1d8;
    }
</style>
</head>
<body>

<div class="title-banner">marques linda</div>

<div class="game-container">
    <div class="header-bar">
        <div class="scores">
            <div class="score-item">
                <span class="score-icon">🍓</span>
                <span id="scoreVal">0</span>
            </div>
            <div class="score-item">
                <span class="score-icon">👑</span>
                <span id="bestVal">0</span>
            </div>
        </div>
        <button id="soundToggle" class="sound-btn" title="Ativar/Desativar Som">🔊</button>
    </div>

    <div class="board-wrapper" id="boardWrapper">
        <canvas id="gameCanvas" width="510" height="450" tabindex="0"></canvas>

        <div id="overlay" class="overlay">
            <h2 id="overlayTitle">Pronta para jogar?</h2>
            <div id="overlayScores" class="overlay-scores" style="display: none;">
                <div class="overlay-score-box">
                    <span>🍓</span>
                    <span id="finalScore">0</span>
                </div>
                <div class="overlay-score-box">
                    <span>👑</span>
                    <span id="finalBest">0</span>
                </div>
            </div>
            <button id="playBtn" class="btn-play">▶ Jogar</button>
            <p class="hint" id="overlayHint">Use as setas, WASD ou deslize na tela</p>
        </div>
    </div>
</div>

<script>
    const canvas = document.getElementById("gameCanvas");
    const ctx = canvas.getContext("2d");
    const scoreVal = document.getElementById("scoreVal");
    const bestVal = document.getElementById("bestVal");
    const overlay = document.getElementById("overlay");
    const overlayTitle = document.getElementById("overlayTitle");
    const overlayScores = document.getElementById("overlayScores");
    const finalScore = document.getElementById("finalScore");
    const finalBest = document.getElementById("finalBest");
    const playBtn = document.getElementById("playBtn");
    const soundToggle = document.getElementById("soundToggle");

    const COLS = 17;
    const ROWS = 15;
    const CELL = canvas.width / COLS; // 30px

    const FRUITS = ["🍓", "🍒", "🍉", "🍑", "🍇", "🍎", "🫐"];

    let snake = [];
    let prevSnake = [];
    let dir = { x: 1, y: 0 };
    let directionQueue = [];
    let food = { x: 12, y: 7, emoji: "🍓" };
    let score = 0;
    let bestScore = Number(localStorage.getItem("marques_linda_snake_best")) || 0;
    let stepDuration = 115; // ms por célula (mais ágil e fluido)
    let lastTime = 0;
    let accumulator = 0;
    let isRunning = false;
    let soundEnabled = true;

    bestVal.textContent = bestScore;

    // Áudio sintetizado
    const AudioCtx = window.AudioContext || window.webkitAudioContext;
    let audioCtx = null;

    function playSound(type) {
        if (!soundEnabled) return;
        if (!audioCtx) audioCtx = new AudioCtx();
        if (audioCtx.state === "suspended") audioCtx.resume();

        const osc = audioCtx.createOscillator();
        const gain = audioCtx.createGain();
        osc.connect(gain);
        gain.connect(audioCtx.destination);

        const now = audioCtx.currentTime;
        if (type === "eat") {
            osc.type = "sine";
            osc.frequency.setValueAtTime(580, now);
            osc.frequency.exponentialRampToValueAtTime(980, now + 0.08);
            gain.gain.setValueAtTime(0.15, now);
            gain.gain.exponentialRampToValueAtTime(0.01, now + 0.11);
            osc.start(now);
            osc.stop(now + 0.11);
        } else if (type === "gameover") {
            osc.type = "triangle";
            osc.frequency.setValueAtTime(260, now);
            osc.frequency.exponentialRampToValueAtTime(100, now + 0.32);
            gain.gain.setValueAtTime(0.2, now);
            gain.gain.exponentialRampToValueAtTime(0.01, now + 0.32);
            osc.start(now);
            osc.stop(now + 0.32);
        }
    }

    soundToggle.addEventListener("click", () => {
        soundEnabled = !soundEnabled;
        soundToggle.textContent = soundEnabled ? "🔊" : "🔇";
        canvas.focus();
    });

    function cloneSnake(arr) {
        return arr.map(s => ({ x: s.x, y: s.y }));
    }

    function resetGame() {
        snake = [
            { x: 4, y: 7 },
            { x: 3, y: 7 },
            { x: 2, y: 7 }
        ];
        prevSnake = cloneSnake(snake);
        dir = { x: 1, y: 0 };
        directionQueue = [];
        score = 0;
        stepDuration = 115;
        isRunning = true;
        accumulator = 0;
        lastTime = performance.now();

        scoreVal.textContent = score;
        overlay.classList.add("hidden");
        spawnFood();
        canvas.focus();
        requestAnimationFrame(gameLoop);
    }

    function spawnFood() {
        let valid = false;
        while (!valid) {
            const x = Math.floor(Math.random() * COLS);
            const y = Math.floor(Math.random() * ROWS);
            valid = !snake.some(s => s.x === x && s.y === y);
            if (valid) {
                const emoji = FRUITS[Math.floor(Math.random() * FRUITS.length)];
                food = { x, y, emoji };
            }
        }
    }

    function enqueueDirection(dx, dy) {
        const lastDir = directionQueue.length > 0 ? directionQueue[directionQueue.length - 1] : dir;
        if (lastDir.x + dx === 0 && lastDir.y + dy === 0) return;
        if (lastDir.x === dx && lastDir.y === dy) return;
        if (directionQueue.length < 3) {
            directionQueue.push({ x: dx, y: dy });
        }
    }

    function step() {
        prevSnake = cloneSnake(snake);

        if (directionQueue.length > 0) {
            dir = directionQueue.shift();
        }

        const head = {
            x: snake[0].x + dir.x,
            y: snake[0].y + dir.y
        };

        // Colisão com bordas
        if (head.x < 0 || head.x >= COLS || head.y < 0 || head.y >= ROWS) {
            return triggerGameOver();
        }

        // Colisão com o próprio corpo
        if (snake.some((s, i) => i !== snake.length - 1 && s.x === head.x && s.y === head.y)) {
            return triggerGameOver();
        }

        snake.unshift(head);

        if (head.x === food.x && head.y === food.y) {
            score += 1;
            scoreVal.textContent = score;
            if (score > bestScore) {
                bestScore = score;
                bestVal.textContent = bestScore;
                localStorage.setItem("marques_linda_snake_best", bestScore);
            }
            stepDuration = Math.max(62, 115 - score * 2.2);
            playSound("eat");
            spawnFood();
            // Mantém alinhamento da interpolação ao crescer
            prevSnake.push({ ...prevSnake[prevSnake.length - 1] });
        } else {
            snake.pop();
        }
    }

    function triggerGameOver() {
        isRunning = false;
        playSound("gameover");

        overlayTitle.textContent = "Fim de Jogo!";
        finalScore.textContent = score;
        finalBest.textContent = bestScore;
        overlayScores.style.display = "flex";
        playBtn.textContent = "↻ Reiniciar";
        overlayHint.textContent = "Ou pressione Enter / Espaço";
        overlay.classList.remove("hidden");
    }

    function draw(alpha) {
        // Fundo escuro com grade sutil (visual diferente do Google)
        ctx.fillStyle = "#180a1c";
        ctx.fillRect(0, 0, canvas.width, canvas.height);

        ctx.strokeStyle = "rgba(255, 126, 179, 0.06)";
        ctx.lineWidth = 1;
        for (let c = 0; c <= COLS; c++) {
            ctx.beginPath();
            ctx.moveTo(c * CELL, 0);
            ctx.lineTo(c * CELL, canvas.height);
            ctx.stroke();
        }
        for (let r = 0; r <= ROWS; r++) {
            ctx.beginPath();
            ctx.moveTo(0, r * CELL);
            ctx.lineTo(canvas.width, r * CELL);
            ctx.stroke();
        }

        // Fruta com leve brilho atrás
        const fx = food.x * CELL + CELL / 2;
        const fy = food.y * CELL + CELL / 2;
        ctx.save();
        ctx.shadowColor = "#ff4da6";
        ctx.shadowBlur = 12;
        ctx.font = `${CELL * 0.8}px sans-serif`;
        ctx.textAlign = "center";
        ctx.textBaseline = "middle";
        ctx.fillText(food.emoji, fx, fy + 1);
        ctx.restore();

        // Posições interpoladas linearmente (movimento liso a 60 FPS)
        const smoothPoints = snake.map((seg, i) => {
            const prev = prevSnake[i] || seg;
            return {
                x: (prev.x + (seg.x - prev.x) * alpha) * CELL + CELL / 2,
                y: (prev.y + (seg.y - prev.y) * alpha) * CELL + CELL / 2
            };
        });

        if (smoothPoints.length > 0) {
            ctx.save();
            ctx.lineCap = "round";
            ctx.lineJoin = "round";
            ctx.shadowColor = "rgba(255, 77, 166, 0.55)";
            ctx.shadowBlur = 14;

            // Gradiente rosa ao longo da cobra
            const headP = smoothPoints[0];
            const tailP = smoothPoints[smoothPoints.length - 1];
            const grad = ctx.createLinearGradient(headP.x, headP.y, tailP.x, tailP.y);
            grad.addColorStop(0, "#ff4da6");
            grad.addColorStop(0.5, "#ff80bf");
            grad.addColorStop(1, "#ff2e88");

            ctx.strokeStyle = grad;
            ctx.lineWidth = CELL * 0.78;
            ctx.beginPath();
            smoothPoints.forEach((p, i) => {
                if (i === 0) ctx.moveTo(p.x, p.y);
                else ctx.lineTo(p.x, p.y);
            });
            ctx.stroke();
            ctx.restore();

            // Cabeça rosa destacada com olhinhos
            ctx.fillStyle = "#ff4da6";
            ctx.beginPath();
            ctx.arc(headP.x, headP.y, CELL * 0.44, 0, Math.PI * 2);
            ctx.fill();

            let ex1, ey1, ex2, ey2, pxOff = 0, pyOff = 0;
            const eyeSpread = 5.5;
            const eyeForward = 4.2;

            if (dir.x === 1) {
                ex1 = headP.x + eyeForward; ey1 = headP.y - eyeSpread;
                ex2 = headP.x + eyeForward; ey2 = headP.y + eyeSpread;
                pxOff = 1.6;
            } else if (dir.x === -1) {
                ex1 = headP.x - eyeForward; ey1 = headP.y - eyeSpread;
                ex2 = headP.x - eyeForward; ey2 = headP.y + eyeSpread;
                pxOff = -1.6;
            } else if (dir.y === -1) {
                ex1 = headP.x - eyeSpread; ey1 = headP.y - eyeForward;
                ex2 = headP.x + eyeSpread; ey2 = headP.y - eyeForward;
                pyOff = -1.6;
            } else {
                ex1 = headP.x - eyeSpread; ey1 = headP.y + eyeForward;
                ex2 = headP.x + eyeSpread; ey2 = headP.y + eyeForward;
                pyOff = 1.6;
            }

            ctx.fillStyle = "#ffffff";
            ctx.beginPath();
            ctx.arc(ex1, ey1, 4.1, 0, Math.PI * 2);
            ctx.arc(ex2, ey2, 4.1, 0, Math.PI * 2);
            ctx.fill();

            ctx.fillStyle = "#2b0d30";
            ctx.beginPath();
            ctx.arc(ex1 + pxOff, ey1 + pyOff, 2.2, 0, Math.PI * 2);
            ctx.arc(ex2 + pxOff, ey2 + pyOff, 2.2, 0, Math.PI * 2);
            ctx.fill();
        }
    }

    function gameLoop(timestamp) {
        if (!isRunning) return;
        const delta = Math.min(timestamp - lastTime, 100);
        lastTime = timestamp;
        accumulator += delta;

        while (accumulator >= stepDuration) {
            step();
            accumulator -= stepDuration;
            if (!isRunning) {
                draw(1);
                return;
            }
        }

        const alpha = accumulator / stepDuration;
        draw(alpha);
        requestAnimationFrame(gameLoop);
    }

    // Teclado
    window.addEventListener("keydown", (e) => {
        const key = e.key.toLowerCase();
        const isArrow = ["arrowup", "arrowdown", "arrowleft", "arrowright"].includes(key);

        if (isArrow || key === " ") e.preventDefault();

        if (!isRunning && (isArrow || key === "enter" || key === " ")) {
            resetGame();
            if (key === "arrowup") enqueueDirection(0, -1);
            else if (key === "arrowdown") enqueueDirection(0, 1);
            else if (key === "arrowleft") enqueueDirection(-1, 0);
            else if (key === "arrowright") enqueueDirection(1, 0);
            return;
        }

        if (key === "arrowup" || key === "w") enqueueDirection(0, -1);
        else if (key === "arrowdown" || key === "s") enqueueDirection(0, 1);
        else if (key === "arrowleft" || key === "a") enqueueDirection(-1, 0);
        else if (key === "arrowright" || key === "d") enqueueDirection(1, 0);
    });

    // Swipe no mobile
    let touchStartX = 0;
    let touchStartY = 0;
    const boardWrapper = document.getElementById("boardWrapper");

    boardWrapper.addEventListener("touchstart", (e) => {
        if (e.touches.length > 0) {
            touchStartX = e.touches[0].clientX;
            touchStartY = e.touches[0].clientY;
        }
    }, { passive: true });

    boardWrapper.addEventListener("touchmove", (e) => {
        if (!isRunning || e.touches.length === 0) return;
        const dx = e.touches[0].clientX - touchStartX;
        const dy = e.touches[0].clientY - touchStartY;

        if (Math.abs(dx) > 18 || Math.abs(dy) > 18) {
            if (Math.abs(dx) > Math.abs(dy)) {
                enqueueDirection(dx > 0 ? 1 : -1, 0);
            } else {
                enqueueDirection(0, dy > 0 ? 1 : -1);
            }
            touchStartX = e.touches[0].clientX;
            touchStartY = e.touches[0].clientY;
        }
    }, { passive: true });

    playBtn.addEventListener("click", resetGame);

    // Renderização inicial
    snake = [
        { x: 4, y: 7 },
        { x: 3, y: 7 },
        { x: 2, y: 7 }
    ];
    prevSnake = cloneSnake(snake);
    draw(1);
</script>
</body>
</html>
"""

components.html(game_html, height=620)
