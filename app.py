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
