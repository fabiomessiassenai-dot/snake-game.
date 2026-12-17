import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Pega-Pega 3D | NPC Inteligente", page_icon="🏃", layout="wide")
st.markdown(
    "<style>.block-container{padding:0!important;margin:0!important;max-width:100%!important;}#MainMenu,footer,header,[data-testid='stToolbar'],[data-testid='stDecoration'],[data-testid='stStatusWidget']{display:none!important;visibility:hidden!important;}.stApp{background:#090d16;overflow:hidden;}</style>",
    unsafe_allow_html=True,
)

game_html = """<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8">
<style>
*{box-sizing:border-box;margin:0;padding:0;font-family:Arial,sans-serif;user-select:none}
html,body{overflow:hidden;background:#090d16;width:100vw;height:100vh;position:fixed;inset:0}
#gameRoot{position:relative;width:100vw;height:100vh;overflow:hidden;background:#090d16}
canvas{display:block;width:100%;height:100%;cursor:crosshair}
#err{position:fixed;top:0;left:0;right:0;background:#b91c1c;color:#fff;padding:8px;font-size:13px;z-index:99;display:none}
#crosshair{position:fixed;top:50%;left:50%;transform:translate(-50%,-50%);pointer-events:none;z-index:10;display:none}
.dot{width:5px;height:5px;border-radius:50%;background:#38bdf8;box-shadow:0 0 4px #000}
#hud{position:fixed;inset:0;pointer-events:none;z-index:5;display:none;color:#fff;font-weight:bold;text-shadow:1px 1px 4px #000}
#timerBox{position:absolute;top:14px;left:50%;transform:translateX(-50%);background:rgba(10,15,28,.86);border:2px solid rgba(56,189,248,.45);padding:8px 24px;border-radius:8px;font-size:24px;letter-spacing:1px;color:#f8fafc}
#timerBox.urgent{border-color:#ef4444;color:#fca5a5}
#statusPill{position:absolute;top:62px;left:50%;transform:translateX(-50%);background:rgba(15,23,42,.78);padding:4px 14px;border-radius:999px;font-size:12px;color:#38bdf8;display:none}
#botDist{position:absolute;top:14px;left:18px;background:rgba(10,15,28,.82);border-left:4px solid #ef4444;padding:10px 16px;border-radius:6px;font-size:15px}
#fsBtn{position:fixed;top:14px;right:18px;pointer-events:auto;background:rgba(15,23,42,.85);color:#f8fafc;border:1px solid rgba(255,255,255,.25);padding:8px 14px;border-radius:6px;font-size:12px;font-weight:bold;cursor:pointer;z-index:16}
#fsBtn:hover{border-color:#38bdf8;color:#7dd3fc}
#controlsTip{position:absolute;bottom:16px;left:50%;transform:translateX(-50%);background:rgba(10,15,28,.82);border:1px solid rgba(255,255,255,.15);padding:8px 18px;border-radius:8px;font-size:13px;color:#e2e8f0;white-space:nowrap}
#banner{position:fixed;top:36%;left:50%;transform:translate(-50%,-50%);background:rgba(9,13,22,.9);padding:16px 36px;border-radius:10px;font-size:28px;font-weight:900;color:#facc15;pointer-events:none;z-index:15;display:none;border:1px solid rgba(250,204,21,.5);text-align:center}
#overlay{position:fixed;inset:0;background:rgba(9,13,22,.88);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:14px;color:#fff;z-index:20;text-align:center;padding:16px}
#overlay h1{font-size:38px;color:#38bdf8;letter-spacing:2px}
#overlay p{color:#cbd5e1;font-size:14px;line-height:1.65;max-width:740px}
#btn{background:#38bdf8;color:#090d16;border:none;padding:14px 44px;font-size:20px;font-weight:900;border-radius:8px;cursor:pointer;box-shadow:0 4px 18px rgba(56,189,248,.35)}
#btn:hover{background:#7dd3fc}
</style>
</head>
<body>
<div id="gameRoot">
<div id="err"></div>
<div id="banner"></div>
<button id="fsBtn" type="button">TELA CHEIA [F]</button>
<div id="overlay">
  <h1>PEGA-PEGA 3D — NPC INTELIGENTE</h1>
  <p>O NPC desvia de paredes, pula obstáculos, faz wall-jump e passa por baixo na <b>mesma velocidade</b> que você por <b>2:00</b>!<br>
  <b>WASD</b>: Mover &nbsp;|&nbsp; <b>Mouse / Setas ← →</b>: Olhar &nbsp;|&nbsp; <b>Espaço</b>: Pular / <b>Wall-Jump</b><br>
  <b>C / Ctrl / S / ↓</b>: Passar por baixo &nbsp;|&nbsp; <b>F</b>: Tela Cheia</p>
  <button id="btn" type="button">COMEÇAR (2:00)</button>
</div>
<div id="crosshair"><div class="dot"></div></div>
<div id="hud">
  <div id="botDist">CAÇADOR: <span id="distVal">--</span>m &nbsp;|&nbsp; VITÓRIAS: <span id="winsVal">0</span></div>
  <div id="timerBox"><span id="timerText">02:00</span></div>
  <div id="statusPill">WALL-JUMP DISPONÍVEL</div>
  <div id="controlsTip"><b>WASD</b>: Correr &nbsp;|&nbsp; <b>Espaço</b>: Pular / Wall-Jump &nbsp;|&nbsp; <b>C / Ctrl</b>: Passar por baixo</div>
</div>
</div>

<script>
window.onerror=function(msg,url,line){
  const e=document.getElementById("err");
  e.style.display="block";e.textContent="ERRO JS: "+msg+" (linha "+line+")";
};
</script>
<script src="https://unpkg.com/three@0.128.0/build/three.min.js"></script>
<script>
(function(){
  if(typeof THREE==="undefined"){
    const e=document.getElementById("err");e.style.display="block";e.textContent="ERRO: Three.js não carregou.";return;
  }

  const root=document.getElementById("gameRoot"),fsBtn=document.getElementById("fsBtn");
  const ov=document.getElementById("overlay"),btn=document.getElementById("btn"),hud=document.getElementById("hud"),ch=document.getElementById("crosshair");
  const timerBox=document.getElementById("timerBox"),timerText=document.getElementById("timerText");
  const distVal=document.getElementById("distVal"),winsVal=document.getElementById("winsVal"),banner=document.getElementById("banner"),statusPill=document.getElementById("statusPill");

  function getViewportSize(){
    return {vw:root.clientWidth||window.innerWidth||900,vh:root.clientHeight||window.innerHeight||600};
  }
  function resizeViewport(){
    const {vw,vh}=getViewportSize();
    camera.aspect=vw/vh;camera.updateProjectionMatrix();renderer.setSize(vw,vh);
  }
  function lockScreenAndPointer(){
    try{if(!document.fullscreenElement&&root.requestFullscreen){const r=root.requestFullscreen();if(r&&r.catch)r.catch(()=>{});}}catch(e){}
    try{if(renderer.domElement.requestPointerLock){const p=renderer.domElement.requestPointerLock();if(p&&p.catch)p.catch(()=>{});}}catch(e){}
  }

  function makeGridTex(){
    const c=document.createElement("canvas");c.width=256;c.height=256;const x=c.getContext("2d");
    x.fillStyle="#182235";x.fillRect(0,0,256,256);
    x.strokeStyle="rgba(56,189,248,0.14)";x.lineWidth=2;
    for(let i=0;i<=256;i+=32){x.beginPath();x.moveTo(i,0);x.lineTo(i,256);x.stroke();x.beginPath();x.moveTo(0,i);x.lineTo(256,i);x.stroke();}
    const t=new THREE.CanvasTexture(c);t.wrapS=t.wrapT=THREE.RepeatWrapping;t.repeat.set(20,20);return t;
  }
  function makeWallTex(){
    const c=document.createElement("canvas");c.width=256;c.height=256;const x=c.getContext("2d");
    x.fillStyle="#26344d";x.fillRect(0,0,256,256);
    x.fillStyle="rgba(56,189,248,0.25)";x.fillRect(0,116,256,12);
    x.strokeStyle="rgba(15,23,42,0.5)";x.lineWidth=3;
    for(let xx=0;xx<256;xx+=64){x.beginPath();x.moveTo(xx,0);x.lineTo(xx,256);x.stroke();}
    const t=new THREE.CanvasTexture(c);t.wrapS=t.wrapT=THREE.RepeatWrapping;t.repeat.set(4,1);return t;
  }

  const scene=new THREE.Scene();
  scene.background=new THREE.Color(0x0c1322);
  scene.fog=new THREE.FogExp2(0x0e172a,0.012);

  const {vw,vh}=getViewportSize();
  const camera=new THREE.PerspectiveCamera(78,vw/vh,0.1,180);
  const renderer=new THREE.WebGLRenderer({antialias:true});
  renderer.setSize(vw,vh);
  renderer.shadowMap.enabled=true;
  renderer.shadowMap.type=THREE.PCFSoftShadowMap;
  root.appendChild(renderer.domElement);

  scene.add(new THREE.HemisphereLight(0x93c5fd,0x0f172a,0.95));
  const dir=new THREE.DirectionalLight(0xe0f2fe,1.15);
  dir.position.set(24,42,20);dir.castShadow=true;
  dir.shadow.mapSize.width=1024;dir.shadow.mapSize.height=1024;
  dir.shadow.camera.left=-45;dir.shadow.camera.right=45;
  dir.shadow.camera.top=45;dir.shadow.camera.bottom=-45;
  scene.add(dir);

  const floor=new THREE.Mesh(new THREE.PlaneGeometry(84,84),new THREE.MeshStandardMaterial({map:makeGridTex(),roughness:0.85}));
  floor.rotation.x=-Math.PI/2;floor.receiveShadow=true;scene.add(floor);

  const wallMat=new THREE.MeshStandardMaterial({map:makeWallTex(),roughness:0.75});
  const jumpMat=new THREE.MeshStandardMaterial({color:0xf59e0b,roughness:0.6});
  const duckMat=new THREE.MeshStandardMaterial({color:0xec4899,roughness:0.6});

  const boxes=[];
  function addBox(x,y,z,bw,bh,bd,mat,isWall=false,bottomY=0,isLow=false,isHigh=false){
    const m=new THREE.Mesh(new THREE.BoxGeometry(bw,bh,bd),mat);
    m.position.set(x,y,z);m.castShadow=true;m.receiveShadow=true;scene.add(m);
    boxes.push({minX:x-bw/2,maxX:x+bw/2,minZ:z-bd/2,maxZ:z+bd/2,bottomY,topY:y+bh/2,isWall,isLow,isHigh});
  }

  addBox(0,3.5,-42,84,7,2,wallMat,true);
  addBox(0,3.5,42,84,7,2,wallMat,true);
  addBox(-42,3.5,0,2,7,84,wallMat,true);
  addBox(42,3.5,0,2,7,84,wallMat,true);
  addBox(-16,3.2,0,2.2,6.4,24,wallMat,true);
  addBox(16,3.2,0,2.2,6.4,24,wallMat,true);
  addBox(0,3.2,-18,24,6.4,2.2,wallMat,true);

  addBox(0,0.58,12,8,1.16,1.4,jumpMat,false,0,true,false);
  addBox(-26,0.58,-12,7,1.16,1.4,jumpMat,false,0,true,false);
  addBox(26,0.58,14,7,1.16,1.4,jumpMat,false,0,true,false);
  addBox(0,0.58,-30,9,1.16,1.4,jumpMat,false,0,true,false);

  addBox(0,2.42,2,9,2.35,1.5,duckMat,false,1.25,false,true);
  addBox(-28,2.42,10,8,2.35,1.5,duckMat,false,1.25,false,true);
  addBox(28,2.42,-10,8,2.35,1.5,duckMat,false,1.25,false,true);
  addBox(0,2.42,24,9,2.35,1.5,duckMat,false,1.25,false,true);

  const botGroup=new THREE.Group();
  const botBody=new THREE.Mesh(new THREE.BoxGeometry(0.85,1.2,0.52),new THREE.MeshStandardMaterial({color:0xdc2626,roughness:0.6}));
  botBody.position.y=1.2;botBody.castShadow=true;
  const botHead=new THREE.Mesh(new THREE.BoxGeometry(0.52,0.52,0.52),new THREE.MeshStandardMaterial({color:0xfca5a5,emissive:0x7f1d1d,emissiveIntensity:0.35}));
  botHead.position.y=2.08;botHead.castShadow=true;
  const botLegL=new THREE.Mesh(new THREE.BoxGeometry(0.32,0.65,0.34),new THREE.MeshStandardMaterial({color:0x1e293b}));
  botLegL.position.set(-0.22,0.32,0);
  const botLegR=new THREE.Mesh(new THREE.BoxGeometry(0.32,0.65,0.34),new THREE.MeshStandardMaterial({color:0x1e293b}));
  botLegR.position.set(0.22,0.32,0);
  botGroup.add(botBody,botHead,botLegL,botLegR);
  scene.add(botGroup);

  const ROUND_SECONDS=120;
  const RUN_SPEED=9.8;
  const CROUCH_SPEED=6.2;
  const JUMP_VEL=10.2;
  const WALL_JUMP_VEL_Y=11.0;
  const WALL_JUMP_IMPULSE=11.5;

  let playing=false,roundOver=false,timeLeft=ROUND_SECONDS,wins=0;
  let yaw=0,pitch=0,vy=0,vx=0,vz=0,onGround=true,crouching=false,nearWallNormal=null;
  let keys={},lastMX=null,lastMY=null,locked=false;
  let botX=0,botZ=-28,botY=0,botVy=0,botVx=0,botVz=0,botOnGround=true,botCrouching=false,botNearWall=null,botPhase=0,botJumpCd=0.35;
  let botSteerX=0,botSteerZ=-1,botStuckTimer=0,botLastCheckX=0,botLastCheckZ=0,botCheckTimer=0;

  const AudioCtx=window.AudioContext||window.webkitAudioContext;let actx=null;
  function sfx(freq,dur,type="sine",vol=0.14){
    try{
      if(!actx)actx=new AudioCtx();if(actx.state==="suspended")actx.resume();
      const n=actx.currentTime,o=actx.createOscillator(),g=actx.createGain();
      o.type=type;o.frequency.setValueAtTime(freq,n);
      o.frequency.exponentialRampToValueAtTime(Math.max(60,freq*0.45),n+dur);
      g.gain.setValueAtTime(vol,n);g.gain.exponentialRampToValueAtTime(0.008,n+dur);
      o.connect(g);g.connect(actx.destination);o.start(n);o.stop(n+dur);
    }catch(e){}
  }

  function formatTime(sec){
    const s=Math.max(0,Math.ceil(sec));
    return String(Math.floor(s/60)).padStart(2,"0")+":"+String(s%60).padStart(2,"0");
  }
  function showBanner(msg,ms=1500){
    banner.innerHTML=msg;banner.style.display="block";
    setTimeout(()=>banner.style.display="none",ms);
  }

  function resetRound(msg){
    roundOver=false;timeLeft=ROUND_SECONDS;
    timerBox.classList.remove("urgent");timerText.textContent=formatTime(timeLeft);
    camera.position.set(0,1.75,28);
    yaw=0;pitch=0;vy=0;vx=0;vz=0;onGround=true;crouching=false;
    botX=0;botZ=-28;botY=0;botVy=0;botVx=0;botVz=0;botOnGround=true;botCrouching=false;botJumpCd=0.35;
    botSteerX=0;botSteerZ=1;botStuckTimer=0;botLastCheckX=botX;botLastCheckZ=botZ;botCheckTimer=0;
    botGroup.position.set(botX,botY,botZ);botGroup.scale.set(1,1,1);
    if(msg)showBanner(msg,1300);
  }

  function canOccupy(x,footY,z,height,radius=0.52){
    const topY=footY+height;
    for(let i=0;i<boxes.length;i++){
      const b=boxes[i];
      if(x+radius>b.minX&&x-radius<b.maxX&&z+radius>b.minZ&&z-radius<b.maxZ){
        if(topY>b.bottomY+0.05&&footY<b.topY-0.05)return false;
      }
    }
    return true;
  }

  function getFloorHeight(x,footY,z,radius=0.45){
    let highest=0;
    for(let i=0;i<boxes.length;i++){
      const b=boxes[i];
      if(x+radius>b.minX&&x-radius<b.maxX&&z+radius>b.minZ&&z-radius<b.maxZ){
        if(footY>=b.topY-0.25&&b.topY>highest)highest=b.topY;
      }
    }
    return highest;
  }

  function detectWallNormal(x,footY,z,isCrouch){
    const probe=0.88,h=isCrouch?0.95:1.75;
    const checks=[
      {dx:probe,dz:0,nx:-1,nz:0},
      {dx:-probe,dz:0,nx:1,nz:0},
      {dx:0,dz:probe,nx:0,nz:-1},
      {dx:0,dz:-probe,nx:0,nz:1}
    ];
    for(let i=0;i<checks.length;i++){
      const c=checks[i];
      if(!canOccupy(x+c.dx,footY,z+c.dz,h,0.45))return {x:c.nx,z:c.nz};
    }
    return null;
  }

  function tryJumpOrWallJump(){
    if(!playing||roundOver)return;
    const footY=camera.position.y-(crouching?0.95:1.75);
    if(onGround){
      vy=JUMP_VEL;onGround=false;crouching=false;
      sfx(480,0.09,"sine",0.14);return;
    }
    const wn=nearWallNormal||detectWallNormal(camera.position.x,footY,camera.position.z,crouching);
    if(wn){
      vy=WALL_JUMP_VEL_Y;vx=wn.x*WALL_JUMP_IMPULSE;vz=wn.z*WALL_JUMP_IMPULSE;
      sfx(660,0.11,"triangle",0.16);
    }
  }

  function chooseSmartDirection(x,footY,z,toX,toZ,h){
    const baseAngle=Math.atan2(toX-x,toZ-z);
    const offsets=[0,0.32,-0.32,0.65,-0.65,1.0,-1.0,1.45,-1.45,2.2,-2.2,Math.PI];
    let bestScore=-Infinity,bestDx=Math.sin(baseAngle),bestDz=Math.cos(baseAngle);

    for(let i=0;i<offsets.length;i++){
      const ang=baseAngle+offsets[i];
      const dx=Math.sin(ang),dz=Math.cos(ang);
      const nearFree=canOccupy(x+dx*1.15,footY,z+dz*1.15,h,0.52);
      const midFree=canOccupy(x+dx*2.35,footY,z+dz*2.35,h,0.52);
      const farFree=canOccupy(x+dx*3.5,footY,z+dz*3.5,h,0.52);

      let score=Math.cos(offsets[i])*10;
      if(nearFree)score+=18; else score-=45;
      if(midFree)score+=12; else score-=20;
      if(farFree)score+=6;

      // Leve bônus de desvio se estiver preso há algum tempo
      if(botStuckTimer>0.35&&Math.abs(offsets[i])>=0.65)score+=14;

      if(score>bestScore){bestScore=score;bestDx=dx;bestDz=dz;}
    }
    return {dx:bestDx,dz:bestDz};
  }

  function updateBotSmartAI(dt){
    const dx=camera.position.x-botX,dz=camera.position.z-botZ;
    const dist=Math.hypot(dx,dz)||1;
    const h=botCrouching?0.95:1.75;

    botCheckTimer+=dt;
    if(botCheckTimer>=0.45){
      const moved=Math.hypot(botX-botLastCheckX,botZ-botLastCheckZ);
      if(moved<0.75)botStuckTimer+=botCheckTimer;
      else botStuckTimer=Math.max(0,botStuckTimer-0.3);
      botLastCheckX=botX;botLastCheckZ=botZ;botCheckTimer=0;
    }

    const chosen=chooseSmartDirection(botX,botY,botZ,camera.position.x,camera.position.z,h);
    botSteerX+=(chosen.dx-botSteerX)*Math.min(1,dt*12);
    botSteerZ+=(chosen.dz-botSteerZ)*Math.min(1,dt*12);
    const sLen=Math.hypot(botSteerX,botSteerZ)||1;
    const dirX=botSteerX/sLen,dirZ=botSteerZ/sLen;

    const lookX=botX+dirX*1.35,lookZ=botZ+dirZ*1.35;
    let needsDuck=false,needsJump=false;
    for(let i=0;i<boxes.length;i++){
      const b=boxes[i];
      if(lookX+0.55>b.minX&&lookX-0.55<b.maxX&&lookZ+0.55>b.minZ&&lookZ-0.55<b.maxZ){
        if(b.isHigh&&botY<b.bottomY+0.6)needsDuck=true;
        else if(!b.isHigh&&!b.isWall&&botY<b.topY-0.15)needsJump=true;
      }
    }
    botCrouching=needsDuck;

    botJumpCd-=dt;
    if(botJumpCd<=0){
      if((needsJump||botStuckTimer>0.85)&&botOnGround){
        botVy=JUMP_VEL;botOnGround=false;botCrouching=false;botJumpCd=0.6;
      }else if(!botOnGround&&(needsJump||botStuckTimer>0.55)){
        const wn=botNearWall||detectWallNormal(botX,botY,botZ,botCrouching);
        if(wn){
          botVy=WALL_JUMP_VEL_Y;
          botVx=wn.x*WALL_JUMP_IMPULSE*0.9+(dx/dist)*5.0;
          botVz=wn.z*WALL_JUMP_IMPULSE*0.9+(dz/dist)*5.0;
          botJumpCd=0.5;botStuckTimer=0;
        }
      }
    }

    const spd=botCrouching?CROUCH_SPEED:RUN_SPEED;
    const wishVx=dirX*spd,wishVz=dirZ*spd;
    const accel=botOnGround?18:7;
    botVx+=(wishVx-botVx)*Math.min(1,dt*accel);
    botVz+=(wishVz-botVz)*Math.min(1,dt*accel);

    const nx=botX+botVx*dt,nz=botZ+botVz*dt;
    if(canOccupy(nx,botY,botZ,h,0.5))botX=nx; else botVx=0;
    if(canOccupy(botX,botY,nz,h,0.5))botZ=nz; else botVz=0;

    botVy-=24*dt;
    botNearWall=detectWallNormal(botX,botY,botZ,botCrouching);
    if(!botOnGround&&botVy<0&&botNearWall&&botVy<-2.6)botVy=-2.6;

    botY+=botVy*dt;
    const gY=getFloorHeight(botX,botY+0.25,botZ,0.45);
    if(botY<=gY){botY=gY;botVy=0;botOnGround=true;}
    else botOnGround=false;

    botGroup.position.set(botX,botY,botZ);
    botGroup.scale.y=botCrouching?0.58:1.0;
    botGroup.lookAt(botX+dirX,botY,botZ+dirZ);
    botPhase+=dt*11;
    botLegL.rotation.x=Math.sin(botPhase)*0.6;
    botLegR.rotation.x=-Math.sin(botPhase)*0.6;
  }

  btn.addEventListener("click",function(){
    playing=true;ov.style.display="none";hud.style.display="block";ch.style.display="block";
    lastMX=null;lastMY=null;resetRound("ROUND INICIADO — 2:00");
    lockScreenAndPointer();resizeViewport();window.focus();
  });
  fsBtn.addEventListener("click",function(){lockScreenAndPointer();resizeViewport();window.focus();});
  document.addEventListener("pointerlockchange",function(){locked=document.pointerLockElement===renderer.domElement;});
  document.addEventListener("fullscreenchange",resizeViewport);
  document.addEventListener("mousemove",function(e){
    if(!playing)return;
    if(locked){yaw-=e.movementX*0.0024;pitch=Math.max(-1.35,Math.min(1.35,pitch-e.movementY*0.0024));}
    else{
      if(lastMX!==null){yaw-=(e.clientX-lastMX)*0.0045;pitch=Math.max(-1.35,Math.min(1.35,pitch-(e.clientY-lastMY)*0.0038));}
      lastMX=e.clientX;lastMY=e.clientY;
    }
  });
  document.addEventListener("mousedown",function(e){if(!playing||e.target===fsBtn)return;if(!locked)lockScreenAndPointer();});
  document.addEventListener("keydown",function(e){
    const k=e.key.toLowerCase();keys[k]=true;
    if(["arrowleft","arrowright","arrowup","arrowdown"," "].includes(k))e.preventDefault();
    if(k==="f")lockScreenAndPointer();
    if(k===" "||k==="w"||k==="arrowup")tryJumpOrWallJump();
    if(k==="c"||k==="control"||k==="s"||k==="arrowdown")crouching=true;
    if(k==="escape"&&playing&&!document.fullscreenElement){playing=false;ov.style.display="flex";hud.style.display="none";ch.style.display="none";}
  });
  document.addEventListener("keyup",function(e){
    const k=e.key.toLowerCase();keys[k]=false;
    if(k==="c"||k==="control"||k==="s"||k==="arrowdown"){
      if(!keys["c"]&&!keys["control"]&&!keys["s"]&&!keys["arrowdown"])crouching=false;
    }
  });
  window.addEventListener("resize",resizeViewport);

  let prev=performance.now();
  function animate(now){
    requestAnimationFrame(animate);
    const dt=Math.min((now-prev)/1000,0.05);prev=now;

    if(playing&&!roundOver){
      timeLeft-=dt;
      timerText.textContent=formatTime(timeLeft);
      if(timeLeft<=20)timerBox.classList.add("urgent");

      if(timeLeft<=0){
        wins++;winsVal.textContent=wins;roundOver=true;
        sfx(720,0.25,"triangle",0.18);
        showBanner("TEMPO ESGOTADO! VOCÊ SOBREVIVEU!",1500);
        setTimeout(()=>resetRound("PRÓXIMO ROUND — 2:00"),1500);
        renderer.render(scene,camera);return;
      }

      if(keys["arrowleft"])yaw+=2.4*dt;
      if(keys["arrowright"])yaw-=2.4*dt;
      camera.rotation.order="YXZ";camera.rotation.y=yaw;camera.rotation.x=pitch;

      const fx=-Math.sin(yaw),fz=-Math.cos(yaw),rx=Math.cos(yaw),rz=-Math.sin(yaw);
      let wishX=0,wishZ=0;
      if(keys["w"]||keys["arrowup"]){wishX+=fx;wishZ+=fz;}
      if(keys["s"]||keys["arrowdown"]){wishX-=fx;wishZ-=fz;}
      if(keys["d"]){wishX+=rx;wishZ+=rz;}
      if(keys["a"]){wishX-=rx;wishZ-=rz;}
      const wLen=Math.hypot(wishX,wishZ);
      const spd=crouching?CROUCH_SPEED:RUN_SPEED;
      if(wLen>0){wishX=(wishX/wLen)*spd;wishZ=(wishZ/wLen)*spd;}

      const accel=onGround?18:7;
      vx+=(wishX-vx)*Math.min(1,dt*accel);
      vz+=(wishZ-vz)*Math.min(1,dt*accel);

      const eyeH=crouching?0.95:1.75;
      let footY=camera.position.y-eyeH;

      const nx=camera.position.x+vx*dt,nz=camera.position.z+vz*dt;
      if(canOccupy(nx,footY,camera.position.z,eyeH))camera.position.x=nx; else vx=0;
      if(canOccupy(camera.position.x,footY,nz,eyeH))camera.position.z=nz; else vz=0;

      vy-=24*dt;
      nearWallNormal=detectWallNormal(camera.position.x,footY,camera.position.z,crouching);
      if(!onGround&&vy<0&&nearWallNormal&&vy<-2.6)vy=-2.6;
      statusPill.style.display=(!onGround&&nearWallNormal)?"block":"none";

      footY+=vy*dt;
      const gY=getFloorHeight(camera.position.x,footY+0.25,camera.position.z);
      if(footY<=gY){footY=gY;vy=0;onGround=true;}
      else onGround=false;
      camera.position.y=footY+(crouching?0.95:1.75);

      updateBotSmartAI(dt);

      const dLen=Math.hypot(camera.position.x-botX,camera.position.z-botZ);
      distVal.textContent=dLen.toFixed(1);
      if(dLen<1.45&&Math.abs(footY-botY)<1.5){
        roundOver=true;
        sfx(170,0.32,"sawtooth",0.22);
        showBanner("O CAÇADOR PEGOU VOCÊ! Reiniciando...",1400);
        setTimeout(()=>resetRound("ROUND REINICIADO — 2:00"),1400);
      }
    }

    renderer.render(scene,camera);
  }
  animate(performance.now());
})();
</script>
</body>
</html>"""

components.html(game_html, height=720)
