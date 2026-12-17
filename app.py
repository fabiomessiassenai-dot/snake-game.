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
    <button id="snd" class="ib" title="Som"><svg id="son" width="24" height="24" viewBox="0 0 24 24" fill="currentColor"><path d="M3 9v6h4l5 5V4L7 9H3zm13.5 3c0-1.77-1.02-3.29-2.5-4.03v8.05c1.48-.73 2.5-2.25 2.5-4.02zM14 3.23v2.06c2.89.86 5 3.54 5 6.71s-2.11 5.85-5 6.71v2.06c4.01-.91 7-4.49 7-8.77s-2.99-7.86-7-8.77z"/></svg><svg id="sof" width="24" height="24" viewBox="0 0 24 24" fill="currentColor" style="display:none"><path d="M16.5 12c0-1.77-1.02-3.29-2.5-4.03v2.21l2.45 2.45c.03-.2.05-.41.05-.63zm2.5 0c0 .94-.2 1.82-.54 2.64l1.51 1.51C20.63 14.91 21 13.5 21 12c0-4.28-2.99-7.86-7-8.77v2.06c2.89.86 5 3.54 5 6.71zM4.27 3L3 4.27 7.73 9H3v6h4l5 5v-6.73l4.25 4.25c-.67.52-1.42.93-2.25 1.18v2.06c1.38-.31 2.63-.95 3.69-1.81L19.73 21 21 19.73l-9-9L4.27 3zM12 4L9.91 6.09 12 8.18V4z"/></svg></button>
  </div>
  <div class="wrap" id="wr">
    <canvas id="c" width="510" height="450" tabindex="0"></canvas>
    <div class="ov" id="ov">
      <div class="card" id="cd" style="display:none">
        <div class="cs"><svg width="38" height="38" viewBox="0 0 32 32"><path d="M16 9C16 4 21 2 23 3 22 7 19 9 16 9Z" fill="#63c737"/><path d="M16 9C15 5 13 4 13 4" stroke="#6d4c41" stroke-width="2.6" stroke-linecap="round" fill="none"/><circle cx="12.5" cy="17.5" r="8.5" fill="#e7471d"/><circle cx="19.5" cy="17.5" r="8.5" fill="#e7471d"/><ellipse cx="11.5" cy="13.5" rx="2.4" ry="1.4" transform="rotate(-30 11.5 13.5)" fill="#ff8f70"/></svg><span id="fsc">0</span></div>
        <div class="cs"><svg width="36" height="36" viewBox="0 0 32 32"><path d="M9 5H23V13C23 17.5 19.8 21 16 21S9 17.5 9 13Z" fill="#f7c91e"/><path d="M9 7H5C5 11.5 6.8 14 9 14M23 7H27C27 11.5 25.2 14 23 14" stroke="#f7c91e" stroke-width="2.5" fill="none" stroke-linecap="round"/><rect x="14" y="20" width="4" height="5" fill="#e5b40e"/><rect x="10" y="25" width="12" height="3.2" rx="1.5" fill="#f7c91e"/></svg><span id="fbs">0</span></div>
      </div>
      <button id="btn" class="btn"><svg width="20" height="20" viewBox="0 0 24 24" fill="currentColor"><path d="M8 5v14l11-7z"/></svg><span id="bt">Jogar</span></button>
    </div>
  </div>
</div>
<script>
const c=document.getElementById("c"),x=c.getContext("2d"),scE=document.getElementById("sc"),bsE=document.getElementById("bs"),ov=document.getElementById("ov"),cd=document.getElementById("cd"),fsc=document.getElementById("fsc"),fbs=document.getElementById("fbs"),btn=document.getElementById("btn"),bt=document.getElementById("bt"),snd=document.getElementById("snd"),son=document.getElementById("son"),sof=document.getElementById("sof");
const C=17,R=15,S=30;let sn=[],d={x:1,y:0},q=[],f={x:12,y:7},sc=0,bs=Number(localStorage.getItem("gs_b"))||0,sp=115,lt=0,ac=0,run=false,ovg=false,se=true,sh=0,pt=0,ax=null,ang=0,grew=false;bsE.textContent=bs;
function sfx(t){if(!se)return;if(!ax)ax=new(window.AudioContext||window.webkitAudioContext)();if(ax.state==="suspended")ax.resume();const n=ax.currentTime,o=ax.createOscillator(),g=ax.createGain();o.connect(g);g.connect(ax.destination);if(t==="e"){o.type="sine";o.frequency.setValueAtTime(520,n);o.frequency.exponentialRampToValueAtTime(920,n+.08);g.gain.setValueAtTime(.16,n);g.gain.exponentialRampToValueAtTime(.01,n+.11);o.start(n);o.stop(n+.11);}else if(t==="t"){o.type="triangle";o.frequency.setValueAtTime(220,n);o.frequency.exponentialRampToValueAtTime(160,n+.03);g.gain.setValueAtTime(.035,n);g.gain.exponentialRampToValueAtTime(.005,n+.035);o.start(n);o.stop(n+.035);}else{o.type="sawtooth";o.frequency.setValueAtTime(190,n);o.frequency.exponentialRampToValueAtTime(70,n+.28);g.gain.setValueAtTime(.18,n);g.gain.exponentialRampToValueAtTime(.01,n+.28);o.start(n);o.stop(n+.28);}}
snd.onclick=()=>{se=!se;son.style.display=se?"block":"none";sof.style.display=se?"none":"block";c.focus();};
function init(){sn=[{x:4,y:7},{x:3,y:7},{x:2,y:7},{x:1,y:7}];d={x:1,y:0};q=[];f={x:12,y:7};sc=0;sp=115;ovg=false;sh=0;ang=0;grew=false;scE.textContent=0;}
function go(){init();run=true;ac=0;lt=performance.now();ov.classList.add("hide");c.focus();requestAnimationFrame(lp);}
function spw(){let ok=0;while(!ok){const fx=Math.floor(Math.random()*C),fy=Math.floor(Math.random()*R);if(!sn.some(p=>p.x===fx&&p.y===fy)){f={x:fx,y:fy};ok=1;}}}
function eq(dx,dy){const l=q.length?q[q.length-1]:d;if(l.x+dx===0&&l.y+dy===0||l.x===dx&&l.y===dy)return;if(q.length<3){q.push({x:dx,y:dy});if(run)sfx("t");}}
function stp(){if(q.length)d=q.shift();const h={x:sn[0].x+d.x,y:sn[0].y+d.y};if(h.x<0||h.x>=C||h.y<0||h.y>=R||sn.some((p,i)=>i!==sn.length-1&&p.x===h.x&&p.y===h.y))return end();sn.unshift(h);if(h.x===f.x&&h.y===f.y){sc++;scE.textContent=sc;if(sc>bs){bs=sc;bsE.textContent=bs;localStorage.setItem("gs_b",bs);}sp=Math.max(68,115-sc*1.6);sfx("e");spw();grew=true;}else{grew=false;sn.pop();}}
function end(){run=false;ovg=true;sh=220;sfx("c");dr(1);setTimeout(()=>{fsc.textContent=sc;fbs.textContent=bs;cd.style.display="flex";bt.textContent="Jogar novamente";ov.classList.remove("hide");},380);}
function dr(a){x.save();if(sh>0){const m=sh/220*4;x.translate((Math.random()-.5)*m,(Math.random()-.5)*m);sh=Math.max(0,sh-16);}for(let r=0;r<R;r++)for(let k=0;k<C;k++){x.fillStyle=(r+k)%2?"#a2d149":"#aad751";x.fillRect(k*S,r*S,S,S);}const fx=f.x*S+15,fy=f.y*S+15,sc1=1+Math.sin(pt/220)*.05;x.save();x.translate(fx,fy);x.scale(sc1,sc1);x.fillStyle="rgba(0,0,0,.14)";x.beginPath();x.ellipse(0,9.5,8,3.2,0,0,7);x.fill();x.strokeStyle="#6d4c41";x.lineWidth=2.6;x.lineCap="round";x.beginPath();x.moveTo(0,-6.5);x.quadraticCurveTo(-1,-11,-2.5,-11.5);x.stroke();x.fillStyle="#5ec630";x.beginPath();x.ellipse(4.5,-9,5,2.8,-.5,0,7);x.fill();x.fillStyle="#e7471d";x.beginPath();x.arc(-3.5,1,7.2,0,7);x.arc(3.5,1,7.2,0,7);x.fill();x.fillStyle="#ff8a65";x.beginPath();x.ellipse(-4.8,-2.6,2.4,1.3,-.6,0,7);x.fill();x.restore();const p=[];const h0=sn[0],h1=sn[1]||h0;p.push({x:(h1.x+(h0.x-h1.x)*a)*S+15,y:(h1.y+(h0.y-h1.y)*a)*S+15});for(let i=1;i<sn.length-1;i++)p.push({x:sn[i].x*S+15,y:sn[i].y*S+15});const t0=sn[sn.length-1],t1=sn[sn.length-2]||t0;if(grew)p.push({x:t0.x*S+15,y:t0.y*S+15});else p.push({x:(t0.x+(t1.x-t0.x)*a)*S+15,y:(t0.y+(t1.y-t0.y)*a)*S+15});const h=p[0],tgt=Math.atan2(h0.y-h1.y,h0.x-h1.x);let df=tgt-ang;while(df>Math.PI)df-=2*Math.PI;while(df<-Math.PI)df+=2*Math.PI;ang+=df*.35;const cx=Math.cos(ang),cy=Math.sin(ang);x.save();x.lineCap="round";x.lineJoin="round";x.strokeStyle="rgba(0,0,0,.12)";x.lineWidth=23;x.beginPath();p.forEach((v,i)=>i?x.lineTo(v.x,v.y+3):x.moveTo(v.x,v.y+3));x.stroke();x.restore();x.lineCap="round";x.lineJoin="round";for(let i=p.length-1;i>0;i--){const u=i/Math.max(1,p.length-1);x.strokeStyle=`rgb(${Math.round(70-u*22)},${Math.round(115-u*30)},${Math.round(232-u*42)})`;x.lineWidth=S*(.78-u*.16);x.beginPath();x.moveTo(p[i].x,p[i].y);x.lineTo(p[i-1].x,p[i-1].y);x.stroke();}if(!ovg&&Math.hypot(h.x-fx,h.y-fy)<72){x.strokeStyle="#e7471d";x.lineWidth=3;x.lineCap="round";x.beginPath();x.moveTo(h.x+cx*8,h.y+cy*8);x.lineTo(h.x+cx*15,h.y+cy*15);x.stroke();}x.fillStyle="#4673e8";x.beginPath();x.arc(h.x,h.y,13,0,7);x.fill();const e1=h.x+cx*3.5-cy*6,y1=h.y+cy*3.5+cx*6,e2=h.x+cx*3.5+cy*6,y2=h.y+cy*3.5-cx*6;x.fillStyle="#4673e8";x.beginPath();x.arc(e1,y1,5.4,0,7);x.arc(e2,y2,5.4,0,7);x.fill();x.fillStyle="#fff";x.beginPath();x.arc(e1,y1,4.1,0,7);x.arc(e2,y2,4.1,0,7);x.fill();if(ovg){x.strokeStyle="#1f2937";x.lineWidth=1.8;[[e1,y1],[e2,y2]].forEach(([ex,ey])=>{x.beginPath();x.moveTo(ex-2.3,ey-2.3);x.lineTo(ex+2.3,ey+2.3);x.moveTo(ex+2.3,ey-2.3);x.lineTo(ex-2.3,ey+2.3);x.stroke();});}else{x.fillStyle="#1f2937";x.beginPath();x.arc(e1+cx*1.6,y1+cy*1.6,2.2,0,7);x.arc(e2+cx*1.6,y2+cy*1.6,2.2,0,7);x.fill();}x.restore();}
function lp(t){pt=t;if(!run){if(ovg&&sh>0){dr(1);requestAnimationFrame(lp);}return;}ac+=Math.min(t-lt,100);lt=t;while(ac>=sp){stp();ac-=sp;if(!run){requestAnimationFrame(lp);return;}}dr(ac/sp);requestAnimationFrame(lp);}
onkeydown=e=>{const k=e.key.toLowerCase(),ia=["arrowup","arrowdown","arrowleft","arrowright"].includes(k);if(ia||k===" ")e.preventDefault();if(!run&&(ia||k==="enter"||k===" ")){go();if(k==="arrowup"||k==="w")eq(0,-1);else if(k==="arrowdown"||k==="s")eq(0,1);else if(k==="arrowleft"||k==="a")eq(-1,0);else if(k==="arrowright"||k==="d")eq(1,0);return;}if(k==="arrowup"||k==="w")eq(0,-1);else if(k==="arrowdown"||k==="s")eq(0,1);else if(k==="arrowleft"||k==="a")eq(-1,0);else if(k==="arrowright"||k==="d")eq(1,0);};
let tx=0,ty=0;const wr=document.getElementById("wr");wr.addEventListener("touchstart",e=>{tx=e.touches[0].clientX;ty=e.touches[0].clientY;},{passive:true});wr.addEventListener("touchmove",e=>{if(!run)return;const dx=e.touches[0].clientX-tx,dy=e.touches[0].clientY-ty;if(Math.abs(dx)>18||Math.abs(dy)>18){if(Math.abs(dx)>Math.abs(dy))eq(dx>0?1:-1,0);else eq(0,dy>0?1:-1);tx=e.touches[0].clientX;ty=e.touches[0].clientY;}},{passive:true});
btn.onclick=go;init();dr(1);
</script>
</body>
</html>"""

components.html(game_html, height=580)
