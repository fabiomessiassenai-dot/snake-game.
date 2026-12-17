import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Jogo da Cobrinha",
    page_icon="🐍",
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
        h1 {
            text-align: center;
            font-weight: 700;
            margin-bottom: 0.25rem;
        }
        .subtitle {
            text-align: center;
            color: #94a3b8;
            font-size: 0.95rem;
            margin-bottom: 1rem;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

st.title("🐍 Jogo da Cobrinha")
st.markdown(
    '<p class="subtitle">Use as <strong>setas do teclado</strong> (ou deslize no celular) para mover</p>',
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
        padding: 6px;
    }
    .game-container {
        width: 100%;
        max-width: 540px;
        border-radius: 12px;
        overflow: hidden;
        box-shadow: 0 10px 28px rgba(0, 0, 0, 0.35);
        background: #578a34;
    }
    /* Barra superior estilo Google Snake */
    .header-bar {
        display: flex;
        align-items: center;
        justify-content: space-between;
        background: #4a752c;
        padding: 12px 18px;
        color: #ffffff;
    }
    .scores {
        display: flex;
        align-items: center;
        gap: 22px;
        font-size: 20px;
        font-weight: 700;
    }
    .score-item {
        display: flex;
        align-items: center;
        gap: 8px;
    }
    .score-icon {
        font-size: 22px;
        line-height: 1;
    }
    .sound-btn {
        background: transparent;
        border: none;
        font-size: 22px;
        cursor: pointer;
        color: #ffffff;
        padding: 4px;
        border-radius: 6px;
        transition: background 0.2s;
    }
    .sound-btn:hover {
        background: rgba(255, 255, 255, 0.15);
    }
    /* Área do tabuleiro */
    .board-wrapper {
        position: relative;
        width: 100%;
        aspect-ratio: 17 / 15;
        background: #578a34;
        padding: 14px;
        touch-action: none;
    }
    canvas {
        display: block;
        width: 100%;
        height: 100%;
        outline: none;
        border-radius: 4px;
    }
    /* Overlay de Início / Fim de Jogo */
    .overlay {
        position: absolute;
        inset: 14px;
        background: rgba(0, 0, 0, 0.5);
        border-radius: 4px;
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: center;
        gap: 16px;
        color: #ffffff;
        text-align: center;
        backdrop-filter: blur(2px);
    }
    .overlay.hidden {
        display: none;
    }
    .overlay h2 {
        font-size: 30px;
        font-weight: 700;
        text-shadow: 0 2px 6px rgba(0, 0, 0, 0.4);
    }
    .overlay-scores {
        display: flex;
        gap: 28px;
        background: #4dc1f9;
        padding: 14px 28px;
        border-radius: 12px;
        box-shadow: 0 6px 14px rgba(0, 0, 0, 0.25);
    }
    .overlay-score-box {
        display: flex;
        flex-direction: column;
        align-items: center;
        gap: 4px;
        font-size: 24px;
        font-weight: 700;
    }
    .btn-play {
        display: flex;
        align-items: center;
        gap: 8px;
        background: #1155cc;
        color: #ffffff;
        border: none;
        padding: 12px 32px;
        font-size: 18px;
        font-weight: 700;
        border-radius: 8px;
        cursor: pointer;
        box-shadow: 0 4px 10px rgba(0, 0, 0, 0.25);
        transition: background 0.15s, transform 0.1s;
    }
    .btn-play:hover {
        background: #1c64e0;
        transform: translateY(-1px);
    }
    .btn-play:active {
        transform: translateY(1px);
    }
    .hint {
        font-size: 14px;
        color: #e2e8f0;
        margin-top: -6px;
    }
</style>
</head>
<body>

<div class="game-container">
    <div class="header-bar">
        <div class="scores">
            <div class="score-item">
                <span class="score-icon">🍎</span>
                <span id="scoreVal">0</span>
            </div>
            <div class="score-item">
                <span class="score-icon">🏆</span>
                <span id="bestVal">0</span>
            </div>
        </div>
        <button id="soundToggle" class="sound-btn" title="Ativar/Desativar Som">🔊</button>
    </div>

    <div class="board-wrapper" id="boardWrapper">
        <canvas id="gameCanvas" width="510" height="450" tabindex="0"></canvas>

        <div id="overlay" class="overlay">
            <h2 id="overlayTitle">Pronto?</h2>
            <div id="overlayScores" class="overlay-scores" style="display: none;">
                <div class="overlay-score-box">
                    <span>🍎</span>
                    <span id="finalScore">0</span>
                </div>
                <div class="overlay-score-box">
                    <span>🏆</span>
                    <span id="finalBest">0</span>
                </div>
            </div>
            <button id="playBtn" class="btn-play">▶ Jogar</button>
            <p class="hint" id="overlayHint">Pressione qualquer seta ou clique em Jogar</p>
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

    // Grade clássica do Google Snake (17 x 15)
    const COLS = 17;
    const ROWS = 15;
    const CELL = canvas.width / COLS; // 30px

    const COLOR_LIGHT = "#aad751";
    const COLOR_DARK = "#a2d149";
    const SNAKE_HEAD_COLOR = "#4673e8";
    const SNAKE_BODY_COLOR = "#4e7cf6";

    const FRUITS = ["🍎", "🍊", "🍓", "🍇", "🍉", "🍒", "🍌", "🥝"];

    let snake = [];
    let prevSnake = [];
    let dir = { x: 1, y: 0 };
    let directionQueue = [];
    let food = { x: 12, y: 7, emoji: "🍎" };
    let score = 0;
    let bestScore = Number(localStorage.getItem("google_snake_best")) || 0;
    let stepDuration = 115; // ms por célula (mais ágil e fluido)
    let lastTime = 0;
    let accumulator = 0;
    let isRunning = false;
    let soundEnabled = true;

    bestVal.textContent = bestScore;

    // Áudio sintetizado via Web Audio API (sem arquivos externos)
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
            osc.frequency.setValueAtTime(520, now);
            osc.frequency.exponentialRampToValueAtTime(880, now + 0.09);
            gain.gain.setValueAtTime(0.18, now);
            gain.gain.exponentialRampToValueAtTime(0.01, now + 0.12);
            osc.start(now);
            osc.stop(now + 0.12);
        } else if (type === "gameover") {
            osc.type = "triangle";
            osc.frequency.setValueAtTime(280, now);
            osc.frequency.exponentialRampToValueAtTime(110, now + 0.35);
            gain.gain.setValueAtTime(0.22, now);
            gain.gain.exponentialRampToValueAtTime(0.01, now + 0.35);
            osc.start(now);
            osc.stop(now + 0.35);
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
                const emoji = score === 0 ? "🍎" : FRUITS[Math.floor(Math.random() * FRUITS.length)];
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

        // Colisão com as bordas
        if (head.x < 0 || head.x >= COLS || head.y < 0 || head.y >= ROWS) {
            return triggerGameOver();
        }

        // Colisão com o próprio corpo (permite entrar no espaço da ponta da cauda que está saindo)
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
                localStorage.setItem("google_snake_best", bestScore);
            }
            stepDuration = Math.max(65, 115 - score * 2.2);
            playSound("eat");
            spawnFood();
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
        playBtn.textContent = "↻ Jogar novamente";
        overlayHint.textContent = "Ou pressione Enter / Espaço";
        overlay.classList.remove("hidden");
    }

    function draw(alpha) {
        // Tabuleiro xadrez verde estilo Google
        for (let r = 0; r < ROWS; r++) {
            for (let c = 0; c < COLS; c++) {
                ctx.fillStyle = (r + c) % 2 === 0 ? COLOR_LIGHT : COLOR_DARK;
                ctx.fillRect(c * CELL, r * CELL, CELL, CELL);
            }
        }

        // Fruta
        ctx.font = `${CELL * 0.8}px sans-serif`;
        ctx.textAlign = "center";
        ctx.textBaseline = "middle";
        ctx.fillText(food.emoji, food.x * CELL + CELL / 2, food.y * CELL + CELL / 2 + 1);

        // Posições interpoladas linearmente (movimento liso a 60 FPS)
        const smoothPoints = snake.map((seg, i) => {
            const prev = prevSnake[i] || seg;
            return {
                x: (prev.x + (seg.x - prev.x) * alpha) * CELL + CELL / 2,
                y: (prev.y + (seg.y - prev.y) * alpha) * CELL + CELL / 2
            };
        });

        if (smoothPoints.length > 0) {
            ctx.lineCap = "round";
            ctx.lineJoin = "round";
            ctx.strokeStyle = SNAKE_BODY_COLOR;
            ctx.lineWidth = CELL * 0.78;

            ctx.beginPath();
            smoothPoints.forEach((p, i) => {
                if (i === 0) ctx.moveTo(p.x, p.y);
                else ctx.lineTo(p.x, p.y);
            });
            ctx.stroke();

            // Cabeça azul destacada com olhos brancos
            const headP = smoothPoints[0];
            ctx.fillStyle = SNAKE_HEAD_COLOR;
            ctx.beginPath();
            ctx.arc(headP.x, headP.y, CELL * 0.43, 0, Math.PI * 2);
            ctx.fill();

            let ex1, ey1, ex2, ey2, pxOff = 0, pyOff = 0;
            const eyeSpread = 5.5;
            const eyeForward = 4;

            if (dir.x === 1) {
                ex1 = headP.x + eyeForward; ey1 = headP.y - eyeSpread;
                ex2 = headP.x + eyeForward; ey2 = headP.y + eyeSpread;
                pxOff = 1.5;
            } else if (dir.x === -1) {
                ex1 = headP.x - eyeForward; ey1 = headP.y - eyeSpread;
                ex2 = headP.x - eyeForward; ey2 = headP.y + eyeSpread;
                pxOff = -1.5;
            } else if (dir.y === -1) {
                ex1 = headP.x - eyeSpread; ey1 = headP.y - eyeForward;
                ex2 = headP.x + eyeSpread; ey2 = headP.y - eyeForward;
                pyOff = -1.5;
            } else {
                ex1 = headP.x - eyeSpread; ey1 = headP.y + eyeForward;
                ex2 = headP.x + eyeSpread; ey2 = headP.y + eyeForward;
                pyOff = 1.5;
            }

            // Parte branca dos olhos
            ctx.fillStyle = "#ffffff";
            ctx.beginPath();
            ctx.arc(ex1, ey1, 4.2, 0, Math.PI * 2);
            ctx.arc(ex2, ey2, 4.2, 0, Math.PI * 2);
            ctx.fill();

            // Pupilas
            ctx.fillStyle = "#111827";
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

    // Controles pelo teclado (Setas e WASD)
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

    // Controles por Swipe (Mobile)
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

    // Desenho inicial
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

components.html(game_html, height=580)
