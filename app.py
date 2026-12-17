import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Snake", page_icon="🐍", layout="centered")
st.markdown("<style>.block-container{padding-top:1.5rem;max-width:680px;}#MainMenu,footer,header{visibility:hidden;}.stApp{background:#202124;}</style>", unsafe_allow_html=True)

game_html = """<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<style>
*{box-sizing:border-box;margin:0;padding:0;font-family:Arial,sans-serif;user-select:none}
body{display:flex;justify-content:center;background:transparent;padding:8px}
.box{width:100%;max-width:540px;border-radius:6px;overflow:hidden;box-shadow:0 8px 25px rgba(0,0,0,.4);background:#578a34}
.top{display:flex;justify-content:space-between;align-items:center;background:#4a752c;padding:12px 20px;color:#fff;font-size:20px;font-weight:bold}
.scores{display:flex;gap:20px}
.wrap{position:relative;padding:14px;background:#578a34;touch-action:none}
canvas{display:block;width:100%;height:auto;outline:none}
.ov{position:absolute;inset:0;background:rgba(0,0,0,.45);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:14px}
.ov.hide{display:none}
.card{background:#4dc1f9;color:#fff;padding:16px 32px;border-radius:8px;display:flex;gap:28px;font-size:24px;font-weight:bold}
button{background:#1155cc;color:#fff;border:none;padding:12px 36px;border-radius:8px;font-size:18px;font-weight:bold;cursor:pointer}
button:hover{background:#1c64e0}
</style>
</head>
<body>
<div class="box">
  <div class="top">
    <div class="scores"><span>🍎 <span id="sc">0</span></span><span>🏆 <span id="bs">0</span></span></div>
  </div>
  <div class="wrap" id="wr">
    <canvas id="c" width="510" height="450" tabindex="0"></canvas>
    <div class="ov" id="ov">
      <div class="card" id="cd" style="display:none"><span>🍎 <span id="fsc">0</span></span><span>🏆 <span id="fbs">0</span></span></div>
      <button id="btn">Jogar</button>
    </div>
  </div>
</div>
<script>
const c=document.getElementById("c"),ctx=c.getContext("2d"),scEl=document.getElementById("sc"),bsEl=document.getElementById("bs"),ov=document.getElementById("ov"),cd=document.getElementById("cd"),fsc=document.getElementById("fsc"),fbs=document.getElementById("fbs"),btn=document.getElementById("btn");
const COLS=17,ROWS=15,CELL=30;
let sn=[],psn=[],dir={x:1,y:0},q=[],fd={x:12,y:7},sc=0,bs=Number(localStorage.getItem("gs_best"))||0,spd=115,lt=0,acc=0,run=false,over=false;
bsEl.textContent=bs;
function cp(a){return a.map(p=>({x:p.x,y:p.y}));}
function init(){sn=[{x:4,y:7},{x:3,y:7},{x:2,y:7}];psn=cp(sn);dir={x:1,y:0};q=[];fd={x:12,y:7};sc=0;spd=115;over=false;scEl.textContent=0;}
function start(){init();run=true;acc=0;lt=performance.now();ov.classList.add("hide");c.focus();requestAnimationFrame(loop);}
function spawn(){let ok=false;while(!ok){const x=Math.floor(Math.random()*COLS),y=Math.floor(Math.random()*ROWS);if(!sn.some(p=>p.x===x&&p.y===y)){fd={x,y};ok=true;}}}
function enq(dx,dy){const l=q.length?q[q.length-1]:dir;if(l.x+dx===0&&l.y+dy===0)return;if(l.x===dx&&l.y===dy)return;if(q.length<3)q.push({x:dx,y:dy});}
function step(){psn=cp(sn);if(q.length)dir=q.shift();const h={x:sn[0].x+dir.x,y:sn[0].y+dir.y};if(h.x<0||h.x>=COLS||h.y<0||h.y>=ROWS||sn.some((p,i)=>i!==sn.length-1&&p.x===h.x&&p.y===h.y))return end();sn.unshift(h);if(h.x===fd.x&&h.y===fd.y){sc++;scEl.textContent=sc;if(sc>bs){bs=sc;bsEl.textContent=bs;localStorage.setItem("gs_best",bs);}spd=Math.max(68,115-sc*2);spawn();psn.push({...psn[psn.length-1]});}else sn.pop();}
function end(){run=false;over=true;draw(0.25);fsc.textContent=sc;fbs.textContent=bs;cd.style.display="flex";btn.textContent="Jogar novamente";ov.classList.remove("hide");}
function draw(a){for(let r=0;r<ROWS;r++)for(let k=0;k<COLS;k++){ctx.fillStyle=(r+k)%2===0?"#aad751":"#a2d149";ctx.fillRect(k*CELL,r*CELL,CELL,CELL);}ctx.fillStyle="#e7471d";ctx.beginPath();ctx.arc(fd.x*CELL+15,fd.y*CELL+16,11,0,Math.PI*2);ctx.fill();ctx.fillStyle="#5ec630";ctx.beginPath();ctx.ellipse(fd.x*CELL+19,fd.y*CELL+4,5,3,-.5,0,Math.PI*2);ctx.fill();const sp=sn.map((s,i)=>{const p=psn[i]||s;return{x:(p.x+(s.x-p.x)*a)*CELL+15,y:(p.y+(s.y-p.y)*a)*CELL+15};});ctx.lineCap="round";ctx.lineJoin="round";ctx.strokeStyle="#4673e8";ctx.lineWidth=23;ctx.beginPath();sp.forEach((p,i)=>i?ctx.lineTo(p.x,p.y):ctx.moveTo(p.x,p.y));ctx.stroke();const h=sp[0];ctx.fillStyle="#4673e8";ctx.beginPath();ctx.arc(h.x,h.y,13,0,Math.PI*2);ctx.fill();let e1=h.x+dir.x*4-dir.y*5.5,y1=h.y+dir.y*4+dir.x*5.5,e2=h.x+dir.x*4+dir.y*5.5,y2=h.y+dir.y*4-dir.x*5.5;ctx.fillStyle="#fff";ctx.beginPath();ctx.arc(e1,y1,4,0,Math.PI*2);ctx.arc(e2,y2,4,0,Math.PI*2);ctx.fill();ctx.fillStyle="#111";ctx.beginPath();ctx.arc(e1+dir.x*1.5,y1+dir.y*1.5,2,0,Math.PI*2);ctx.arc(e2+dir.x*1.5,y2+dir.y*1.5,2,0,Math.PI*2);ctx.fill();}
function loop(t){if(!run)return;acc+=Math.min(t-lt,100);lt=t;while(acc>=spd){step();acc-=spd;if(!run)return;}draw(acc/spd);requestAnimationFrame(loop);}
window.addEventListener("keydown",e=>{const k=e.key.toLowerCase();if(["arrowup","arrowdown","arrowleft","arrowright"," "].includes(k))e.preventDefault();if(!run&&["arrowup","arrowdown","arrowleft","arrowright","enter"," "].includes(k)){start();return;}if(k==="arrowup"||k==="w")enq(0,-1);else if(k==="arrowdown"||k==="s")enq(0,1);else if(k==="arrowleft"||k==="a")enq(-1,0);else if(k==="arrowright"||k==="d")enq(1,0);});
let tx=0,ty=0;document.getElementById("wr").addEventListener("touchstart",e=>{tx=e.touches[0].clientX;ty=e.touches[0].clientY;},{passive:true});
document.getElementById("wr").addEventListener("touchmove",e=>{if(!run)return;const dx=e.touches[0].clientX-tx,dy=e.touches[0].clientY-ty;if(Math.abs(dx)>18||Math.abs(dy)>18){if(Math.abs(dx)>Math.abs(dy))enq(dx>0?1:-1,0);else enq(0,dy>0?1:-1);tx=e.touches[0].clientX;ty=e.touches[0].clientY;}},{passive:true});
btn.addEventListener("click",start);init();draw(1);
</script>
</body>
</html>"""

components.html(game_html, height=560)
