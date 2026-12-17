import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Snake",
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
        #MainMenu, footer, header {
            visibility: hidden;
        }
        .stApp {
            background-color: #202124;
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
        font-family: Roboto, -apple-system, BlinkMacSystemFont, "Segoe UI", Arial, sans-serif;
        user-select: none;
        -webkit-user-select: none;
    }
    body {
        background: transparent;
        display: flex;
        align-items: center;
        justify-content: center;
        overflow: hidden;
        padding: 8px;
    }
    .game-shell {
        width: 100%;
        max-width: 600px;
        border-radius: 6px;
        overflow: hidden;
        box-shadow: 0 8px 28px rgba(0, 0, 0, 0.45);
        background: #578a34;
    }
    .top-bar {
        display: flex;
        align-items: center;
        justify-content: space-between;
        background: #4a752c;
        height: 62px;
        padding: 0 22px;
        color: #ffffff;
    }
    .score-group {
        display: flex;
        align-items: center;
        gap: 26px;
    }
    .score-box {
        display: flex;
        align-items: center;
        gap: 8px;
        font-size: 22px;
        font-weight: 500;
        letter-spacing: 0.3px;
    }
    .icon-btn {
        background: transparent;
        border: none;
        cursor: pointer;
        width: 38px;
        height: 38px;
        border-radius: 50%;
        display: flex;
        align-items: center;
        justify-content: center;
        color: #ffffff;
        transition: background 0.15s;
    }
    .icon-btn:hover {
        background: rgba(255, 255, 255, 0.14);
    }
    .board-frame {
        position: relative;
        width: 100%;
        aspect-ratio: 17 / 15;
        background: #578a34;
        padding: 18px 22px 22px 22px;
        touch-action: none;
    }
    canvas {
        display: block;
        width: 100%;
        height: 100%;
        outline: none;
    }
    .overlay {
        position: absolute;
        inset: 0;
        background: rgba(0, 0, 0, 0.35);
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: center;
        gap: 18px;
        z-index: 10;
        transition: opacity 0.2s;
    }
    .overlay.hidden {
        display: none;
    }
    .score-card {
        background: #4dc1f9;
        width: 300px;
        border-radius: 8px;
        padding: 24px 20px;
        display: flex;
        justify-content: space-around;
        align-items: center;
        box-shadow: 0 6px 18px rgba(0, 0, 0, 0.28);
        color: #ffffff;
    }
    .card-stat {
        display: flex;
        flex-direction: column;
        align-items: center;
        gap: 8px;
        font-size: 28px;
        font-weight: 500;
    }
    .play-btn {
        background: #1155cc;
        color: #ffffff;
        border: none;
        width: 300px;
        height: 54px;
        border-radius: 8px;
        font-size: 20px;
        font-weight: 500;
        cursor: pointer;
        display: flex;
        align-items: center;
        justify-content: center;
        gap: 10px;
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.28);
        transition: background 0.15s, transform 0.08s;
    }
    .play-btn:hover {
        background: #155fd9;
    }
    .play-btn:active {
        transform: scale(0.98);
    }
    .start-hint {
        color: rgba(255, 255, 255, 0.92);
        font-size: 14px;
        font-weight: 500;
        text-shadow: 0 1px 4px rgba(0,0,0,0.45);
    }
</style>
</head>
<body>

<div class="game-shell">
    <div class="top-bar">
        <div class="score-group">
            <div class="score-box">
                <svg width="26" height="26" viewBox="0 0 32 32">
                    <path d="M16 9 C16 4, 21 2, 23 3 C22 7, 19 9, 16 9 Z" fill="#63c737"/>
                    <path d="M16 9 C15 5, 13 4, 13 4" stroke="#6d4c41" stroke-width="2.6" stroke-linecap="round" fill="none"/>
                    <circle cx="12.5" cy="17.5" r="8.5" fill="#e7471d"/>
                    <circle cx="19.5" cy="17.5" r="8.5" fill="#e7471d"/>
                    <ellipse cx="11.5" cy="13.5" rx="2.4" ry="1.4" transform="rotate(-30 11.5 13.5)" fill="#ff8f70"/>
                </svg>
                <span id="scoreText">0</span>
            </div>
            <div class="score-box">
                <svg width="25" height="25" viewBox="0 0 32 32">
                    <path d="M9 5 H23 V13 C23 17.5 19.8 21 16 21 C12.2 21 9 17.5 9 13 Z" fill="#f7c91e"/>
                    <path d="M9 7 H5 C5 11.5 6.8 14 9 14" stroke="#f7c91e" stroke-width="2.5" fill="none" stroke-linecap="round"/>
                    <path d="M23 7 H27 C27 11.5 25.2 14 23 14" stroke="#f7c91e" stroke-width="2.5" fill="none" stroke-linecap="round"/>
                    <rect x="14" y="20" width="4" height="5" fill="#e5b40e"/>
                    <rect x="10" y="25" width="12" height="3.2" rx="1.5" fill="#f7c91e"/>
                </svg>
                <span id="bestText">0</span>
            </div>
        </div>
        <button id="soundBtn" class="icon-btn" title="Som">
            <svg id="soundOnIcon" width="24" height="24" viewBox="0 0 24 24" fill="currentColor">
                <path d="M3 9v6h4l5 5V4L7 9H3zm13.5 3c0-1.77-1.02-3.29-2.5-4.03v8.05c1.48-.73 2.5-2.25 2.5-4.02zM14 3.23v2.06c2.89.86 5 3.54 5 6.71s-2.11 5.85-5 6.71v2.06c4.01-.91 7-4.49 7-8.77s-2.99-7.86-7-8.77z"/>
            </svg>
            <svg id="soundOffIcon" width="24" height="24" viewBox="0 0 24 24" fill="currentColor" style="display:none;">
                <path d="M16.5 12c0-1.77-1.02-3.29-2.5-4.03v2.21l2.45 2.45c.03-.2.05-.41.05-.63zm2.5 0c0 .94-.2 1.82-.54 2.64l1.51 1.51C20.63 14.91 21 13.5 21 12c0-4.28-2.99-7.86-7-8.77v2.
