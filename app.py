# meu primeiro app
import streamlit as st
import streamlit.components.v1 as components

# Configuração da página
st.set_page_config(
    page_title="Jogo da Cobrinha | Mouse & Touch",
    page_icon="🐍",
    layout="centered",
)

# Estilo limpo para o container do Streamlit
st.markdown(
    """
    <style>
        .block-container {
            padding-top: 1.5rem;
            padding-bottom: 1rem;
            max-width: 720px;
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
    '<p class="subtitle">Mova o mouse (ou deslize o dedo na tela) para guiar a cobrinha</p>',
    unsafe_allow_html=True,
)

# Menu lateral opcional para ajustes iniciais
with st.sidebar:
    st.header("ℹ️ Como Jogar")
    st.markdown(
        """
        - **Desktop:** Mova o ponteiro do mouse dentro da arena para direcionar a cobrinha.
        - **Mobile:** Toque e arraste o dedo na tela.
        - **Objetivo:** Coma as frutas para crescer, ganhar **+1 ponto**, trocar o tipo de fruta e aumentar a velocidade.
        - **Fim de jogo:** Ocorre quando a cobrinha colide com o próprio corpo.
        """
    )
    st.divider()
    atravessar_bordas = st.toggle(
        "Atravessar bordas da tela",
        value=True,
        help="Como o objetivo é encerrar ao colidir com ela mesma, deixar ativado evita bater na parede.",
    )

# Código HTML + CSS + JavaScript injetado no Streamlit
game_html = f"""
<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no" />
<style>
    * {{
        box-sizing: border-box;
        margin: 0;
        padding: 0;
        font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
        user-select: none;
        -webkit-user-select: none;
    }}
    body {{
        background: transparent;
        display: flex;
        flex-direction: column;
        align-items: center;
        color: #f8fafc;
        overflow: hidden;
        padding: 6px;
    }}
    .hud {{
        width: 100%;
        max-width: 600px;
        display: flex;
        justify-content: space-between;
        align-items: center;
        background: #1e293b;
        border: 1px solid #334155;
        border-radius: 12px;
        padding: 10px 18px;
        margin-bottom: 10px;
        font-size: 16px;
    }}
    .hud strong {{
        color: #10b981;
        font-size: 20px;
    }}
    .hud .speed-badge {{
        font-size: 13px;
        color: #cbd5e1;
        background: #0f172a;
        padding: 4px 10px;
        border-radius: 20px;
        border: 1px solid #334155;
    }}
    .arena-wrapper {{
        position: relative;
        width: 100%;
        max-width: 600px;
        aspect-ratio: 4 / 3;
        border-radius: 14px;
        overflow: hidden;
        border: 2px solid #334155;
        box-shadow: 0 12px 30px rgba(0, 0, 0, 0.4);
        background: #0f172a;
        touch-action: none; /* Impede rolagem da página no mobile */
    }}
    canvas {{
        display: block;
        width: 100%;
        height: 100%;
        cursor: crosshair;
    }}
    .overlay {{
        position: absolute;
        inset: 0;
        background: rgba(15, 23, 42, 0.88);
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: center;
        gap: 12px;
        text-align: center;
        padding: 20px;
        backdrop-filter: blur(3px);
    }}
    .overlay.hidden {{
        display: none;
    }}
    .overlay h2 {{
        font-size: 32px;
        color: #f8fafc;
    }}
    .overlay p {{
        font-size: 17px;
        color: #cbd5e1;
    }}
    .final-score {{
        font-size: 24px;
        font-weight: 700;
        color: #10b981;
    }}
    .btn-restart {{
        margin-top: 6px;
        background: #10b981;
        color: #0f172a;
        border: none;
        padding: 12px 28px;
        font-size: 16px;
        font-weight: 700;
        border-radius: 10px;
        cursor: pointer;
        transition: background 0.2s, transform 0.1s;
    }}
    .btn-restart:hover {{
        background: #34d399;
        transform: translateY(-1px);
    }}
    .btn-restart:active {{
        transform: translateY(1px);
    }}
</style>
</head>
<body>

    <!-- Placar visível desde o início em 0 -->
    <div class="hud">
        <div>Placar: <strong id="scoreDisplay">0</strong></div>
        <div class="speed-badge">Velocidade: <span id="speedDisplay">1.0x</span></div>
    </div>

    <!-- Arena sem obstáculos -->
    <div class="arena-wrapper" id="arenaWrapper">
        <canvas id="gameCanvas" width="600" height="450"></canvas>

        <!-- Tela de Fim de Jogo -->
        <div id="gameOverOverlay" class="overlay hidden">
            <h2>Fim de Jogo!</h2>
            <p>A cobrinha colidiu com o próprio corpo.</p>
            <div class="final-score">Placar Final: <span id="finalScore">0</span></div>
            <button id="restartBtn" class="btn-restart">Reiniciar</button>
        </div>
    </div>

<script>
    const canvas = document.getElementById("gameCanvas");
    const ctx = canvas.getContext("2d");
    const scoreDisplay = document.getElementById("scoreDisplay");
    const speedDisplay = document.getElementById("speedDisplay");
    const gameOverOverlay = document.getElementById("gameOverOverlay");
    const finalScoreEl = document.getElementById("finalScore");
    const restartBtn = document.getElementById("restartBtn");

    const WRAP_WALLS = {"true" if atravessar_bordas else "false"};

    // Lista de frutas disponíveis (alterna a cada ponto)
    const FRUITS = ["🍎", "🍌", "🍓", "🍇", "🍊", "🍒", "🍉", "🥝", "🍍"];

    // Parâmetros físicos
    const HEAD_RADIUS = 10;
    const BODY_RADIUS = 8.5;
    const SEGMENT_SPACING = 5; // Distância em px entre segmentos do corpo
    const BASE_SPEED = 2.6;    // Velocidade inicial
    const SPEED_INCREMENT = 0.22; // Aumento por fruta
    const MAX_SPEED = 8.5;

    let snake = [];       // Lista de pontos {{x, y}}
    let targetLength = 0; // Quantidade desejada de segmentos
    let angle = 0;        // Ângulo atual em radianos
    let targetPos = null; // Posição do mouse/touch
    let speed = BASE_SPEED;
    let score = 0;
    let fruit = {{ x: 0, y: 0, emoji: FRUITS[0], radius: 14 }};
    let lastFruitIndex = -1;
    let isGameOver = false;
    let animFrameId = null;

    function initGame() {{
        score = 0;
        speed = BASE_SPEED;
        isGameOver = false;
        angle = 0;

        // Começa pequena no centro da tela
        const startX = canvas.width / 2;
        const startY = canvas.height / 2;
        targetLength = 10;
        snake = [];
        for (let i = 0; i < targetLength; i++) {{
            snake.push({{ x: startX - i * SEGMENT_SPACING, y: startY }});
        }}

        targetPos = {{ x: startX + 120, y: startY }};
        scoreDisplay.textContent = "0";
        speedDisplay.textContent = "1.0x";
        gameOverOverlay.classList.add("hidden");

        spawnFruit();

        if (animFrameId) cancelAnimationFrame(animFrameId);
        loop();
    }}

    function spawnFruit() {{
        const margin = 32;
        let newIndex;
        // Garante que a nova fruta seja diferente da anterior
        do {{
            newIndex = Math.floor(Math.random() * FRUITS.length);
        }} while (newIndex === lastFruitIndex && FRUITS.length > 1);
        lastFruitIndex = newIndex;

        let x, y, tooClose;
        do {{
            x = margin + Math.random() * (canvas.width - margin * 2);
            y = margin + Math.random() * (canvas.height - margin * 2);
            tooClose = snake.some(seg => Math.hypot(seg.x - x, seg.y - y) < 30);
        }} while (tooClose);

        fruit = {{
            x,
            y,
            emoji: FRUITS[newIndex],
            radius: 14
        }};
    }}

    // Converte coordenadas da tela para o sistema interno do canvas
    function updatePointerPosition(clientX, clientY) {{
        const rect = canvas.getBoundingClientRect();
        const scaleX = canvas.width / rect.width;
        const scaleY = canvas.height / rect.height;
        targetPos = {{
            x: (clientX - rect.left) * scaleX,
            y: (clientY - rect.top) * scaleY
        }};
    }}

    // Eventos de Mouse (Desktop)
    canvas.addEventListener("mousemove", (e) => {{
        updatePointerPosition(e.clientX, e.clientY);
    }});

    // Eventos de Touch (Mobile)
    canvas.addEventListener("touchstart", (e) => {{
        if (e.touches.length > 0) {{
            e.preventDefault();
            updatePointerPosition(e.touches[0].clientX, e.touches[0].clientY);
        }}
    }}, {{ passive: false }});

    canvas.addEventListener("touchmove", (e) => {{
        if (e.touches.length > 0) {{
            e.preventDefault();
            updatePointerPosition(e.touches[0].clientX, e.touches[0].clientY);
        }}
    }}, {{ passive: false }});

    function triggerGameOver() {{
        isGameOver = true;
        finalScoreEl.textContent = score;
        gameOverOverlay.classList.remove("hidden");
    }}

    function update() {{
        if (isGameOver) return;

        const head = snake[0];

        // Calcula o ângulo em direção ao mouse/touch
        if (targetPos) {{
            const dx = targetPos.x - head.x;
            const dy = targetPos.y - head.y;
            if (Math.hypot(dx, dy) > 8) {{
                angle = Math.atan2(dy, dx);
            }}
        }}

        // Move a cabeça
        let newX = head.x + Math.cos(angle) * speed;
        let newY = head.y + Math.sin(angle) * speed;

        // Comportamento nas bordas
        if (WRAP_WALLS) {{
            if (newX < 0) newX = canvas.width;
            if (newX > canvas.width) newX = 0;
            if (newY < 0) newY = canvas.height;
            if (newY > canvas.height) newY = 0;
        }} else {{
            if (newX < HEAD_RADIUS || newX > canvas.width - HEAD_RADIUS ||
                newY < HEAD_RADIUS || newY > canvas.height - HEAD_RADIUS) {{
                return triggerGameOver();
            }}
        }}

        // Atualiza os segmentos seguindo a cabeça de forma contínua
        snake.unshift({{ x: newX, y: newY }});
        while (snake.length > targetLength) {{
            snake.pop();
        }}

        // Verifica se comeu a fruta
        const distFruit = Math.hypot(newX - fruit.x, newY - fruit.y);
        if (distFruit < HEAD_RADIUS + fruit.radius) {{
            score += 1;
            targetLength += 5; // Aumenta o tamanho da cobrinha
            speed = Math.min(BASE_SPEED + score * SPEED_INCREMENT, MAX_SPEED);

            scoreDisplay.textContent = score;
            speedDisplay.textContent = (speed / BASE_SPEED).toFixed(1) + "x";

            spawnFruit(); // Troca de fruta e reposiciona
        }}

        // Verifica colisão com o próprio corpo (ignora os primeiros segmentos do "pescoço")
        const ignoreSegments = 14;
        for (let i = ignoreSegments; i < snake.length; i++) {{
            const seg = snake[i];
            const dist = Math.hypot(newX - seg.x, newY - seg.y);
            // Ignora distância grande caso tenha atravessado a borda
            if (dist < HEAD_RADIUS + BODY_RADIUS - 7) {{
                return triggerGameOver();
            }}
        }}
    }}

    function draw() {{
        // Fundo limpo (sem obstáculos)
        ctx.fillStyle = "#0f172a";
        ctx.fillRect(0, 0, canvas.width, canvas.height);

        // Desenha a fruta
        ctx.font = "26px sans-serif";
        ctx.textAlign = "center";
        ctx.textBaseline = "middle";
        ctx.fillText(fruit.emoji, fruit.x, fruit.y + 2);

        // Desenha o corpo da cobra (do rabo até a cabeça)
        for (let i = snake.length - 1; i >= 0; i--) {{
            const seg = snake[i];
            const prev = snake[i - 1];

            // Não desenha se houver salto de teletransporte na borda
            if (prev && Math.hypot(seg.x - prev.x, seg.y - prev.y) > 50) {{
                continue;
            }}

            const isHead = i === 0;
            ctx.beginPath();
            ctx.arc(seg.x, seg.y, isHead ? HEAD_RADIUS : BODY_RADIUS, 0, Math.PI * 2);
            ctx.fillStyle = isHead ? "#34d399" : (i % 2 === 0 ? "#10b981" : "#059669");
            ctx.fill();

            // Olhos na cabeça acompanhando o ângulo
            if (isHead) {{
                const eyeOffset = 5;
                const eyeDist = 4;
                const ex1 = seg.x + Math.cos(angle - 0.6) * eyeOffset;
                const ey1 = seg.y + Math.sin(angle - 0.6) * eyeOffset;
                const ex2 = seg.x + Math.cos(angle + 0.6) * eyeOffset;
                const ey2 = seg.y + Math.sin(angle + 0.6) * eyeOffset;

                ctx.fillStyle = "#0f172a";
                ctx.beginPath();
                ctx.arc(ex1, ey1, 2.2, 0, Math.PI * 2);
                ctx.arc(ex2, ey2, 2.2, 0, Math.PI * 2);
                ctx.fill();
            }}
        }}
    }}

    function loop() {{
        update();
        draw();
        if (!isGameOver) {{
            animFrameId = requestAnimationFrame(loop);
        }}
    }}

    restartBtn.addEventListener("click", initGame);

    // Inicia o jogo automaticamente ao abrir a tela
    initGame();
</script>
</body>
</html>
"""

# Renderiza o jogo no Streamlit
components.html(game_html, height=540)
