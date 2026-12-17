import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Snake", page_icon="🐍", layout="centered")
st.markdown("<style>.block-container{padding-top:1rem;max-width:680px;}#MainMenu,footer,header{visibility:hidden;}.stApp{background:#202124;}</style>", unsafe_allow_html=True)

game_html = """<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<style>
*{box-sizing:border-box;margin:0;padding:0;font-family:Roboto,Arial,sans-serif;user-select:none}
body{display:flex;justify-content:center;background:transparent;padding:6px}
.box{width:100%;max-width:560px;border-radius:6px;overflow:hidden;box-shadow:0 8px 28px rgba(0,0,0,.45);background:#578a34}
.top{display:flex;justify-content:space-between;align-items:center;background:#4a752c;height:60px;padding:0 20px;color:#fff}
.scores{display:flex;gap:24px;font-size:22px;font-weight:500}
.sb{display:flex;align-items:center;gap:8px}
.ib{background:none;border:none;color:#fff;cursor:pointer;padding:6px;border-radius:50%;display:flex}
.ib:hover{background:rgba(255,255,255,.15)}
.wrap{position:relative;padding:16px 20px 20px;background:#578a34;touch-action:none}
canvas{display:block;width:100%;height:auto;outline:none}
.ov{position:absolute;inset:0;background:rgba(0,0,0,.35);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:16px}
.ov.hide{display:none}
.card{background:#4dc1f9;color:#fff;width:290px;padding:22px 20px;border-radius:8px;display:flex;justify-content:space-around;font-size:28px;font-weight:500;box-shadow:0 6px 18px rgba(0,0,0,.28)}
.cs{display:flex;flex-direction:column;align-items:center;gap:6px}
.btn{background:#1155cc;color:#fff;border:none;width:290px;height:52px;border-radius:8px;font-size:20px;font-weight:500;cursor:pointer;display:flex;align-items:center;justify-content:center;gap:8px;box-shadow:0 4px 12px rgba(0,0,0,.28)}
.btn:hover{background:#155fd9}
</style>
</head>
<body>
<div class="box">
  <div class="top">
    <div class="scores">
      <div class="sb"><svg width="26" height="26" viewBox="0 0 32 32"><path d="M16 9C16 4 21 2 23 3 22 7 19 9 16 9Z" fill="#63c737"/><path d="M16 9C15 5 13 4 13 4" stroke="#6d4c41" stroke-width="2.6" stroke-linecap="round" fill="none"/><circle cx="12.5" cy="17.5" r="8.5" fill="#e7471d"/><circle cx="19.5" cy="17.5" r="8.5" fill="#e7471d"/><ellipse cx="11.5" cy="13.5" rx="2.4" ry="1.4" transform="rotate(-30 11.5 13.5)" fill="#ff8f70"/></svg><span id="sc">0</span></div>
      <div class="sb"><svg width="25" height="25" viewBox="0 0 32 32"><path d="M9 5H23V13C23 17.5 19.8 21 16 21S9 17.5 9 13Z" fill="#f7c91e"/><path d="M9 7H5C5 11.5 6.8 14 9 14M23 7H27C27 11.5 25.2 14 23 14" stroke="#f7c91e" stroke-width="2.5" fill="none" stroke-linecap="round"/><rect x="14" y="20" width="4" height="5" fill="#e5b40e"/><rect x="10" y="25" width="12" height="3.2" rx="1.5" fill="#f7c91e"/></svg><span id="bs">0</span></div>
    </div>
    <button id="snd" class="ib" title="Som"><svg id="son" width="24" height="24" viewBox="0 0 24 24" fill="currentColor"><path d="M3 9v6h4l5 5V4L7 9H3zm13.5 3c0-1.77-1.02-3.29-2.5-4.03v8.05c1.48-.73 2.5-2.25 2.5-4.02zM14 3.23v2.06c2.89.86 5 3.54 5 6.71s-2.11 5.85-5 6.71v2.06c4.01-.91 7-4.49 7-8.77s-2.9
