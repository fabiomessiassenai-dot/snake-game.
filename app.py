import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Valorant 3D Tático 5v5", page_icon="🎯", layout="wide")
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
.ch{position:absolute;background:#38f8b4;box-shadow:0 0 3px #000}
#ch-t{width:2px;height:9px;left:-1px;top:-13px}
#ch-b{width:2px;height:9px;left:-1px;top:4px}
#ch-l{width:9px;height:2px;top:-1px;left:-13px}
#ch-r{width:9px;height:2px;top:-1px;left:4px}
#hud{position:fixed;inset:0;pointer-events:none;z-index:5;display:none;color:#fff;font-weight:bold;text-shadow:1px 1px 4px #000}
#topHud{position:absolute;top:12px;left:50%;transform:translateX(-50%);background:rgba(10,15,28,.82);border:1px solid rgba(255,255,255,.16);padding:8px 22px;border-radius:6px;font-size:17px;display:flex;gap:16px;align-items:center}
#fsBtn{position:fixed;top:12px;right:18px;pointer-events:auto;background:rgba(15,23,42,.85);color:#f8fafc;border:1px solid rgba(255,255,255,.25);padding:8px 14px;border-radius:6px;font-size:12px;font-weight:bold;cursor:pointer;z-index:16}
#fsBtn:hover{border-color:#fb7185;color:#fda4af}
.atkCol{color:#fb7185}.defCol{color:#2dd4bf}
#siteBadge{position:absolute;top:56px;left:50%;transform:translateX(-50%);background:rgba(15,23,42,.72);border:1px solid rgba(251,113,133,.4);padding:3px 12px;border-radius:4px;font-size:12px;color:#fda4af;letter-spacing:1px}
#lockTip{position:absolute;top:82px;left:50%;transform:translateX(-50%);background:rgba(0,0,0,.62);padding:4px 12px;border-radius:4px;font-size:12px;color:#e5e7eb;display:none}
#banner{position:fixed;top:36%;left:50%;transform:translate(-50%,-50%);background:rgba(9,13,22,.88);padding:14px 36px;border-radius:8px;font-size:26px;font-weight:bold;color:#fb7185;pointer-events:none;z-index:15;display:none;border:1px solid rgba(251,113,133,.5)}
#botLeft{position:absolute;bottom:16px;left:20px;background:rgba(10,15,28,.78);border-left:4px solid #2dd4bf;padding:10px 16px;border-radius:4px;font-size:22px;color:#2dd4bf}
#skillsBar{position:absolute;bottom:16px;left:50%;transform:translateX(-50%);display:flex;gap:10px}
.sk{background:rgba(10,15,28,.8);border:1px solid rgba(255,255,255,.22);border-radius:6px;padding:7px 12px;font-size:13px;color:#f8fafc;min-width:86px;text-align:center}
.sk b{color:#fb7185}
.sk.ready{border-color:#2dd4bf}
#botRight{position:absolute;bottom:16px;right:20px;background:rgba(10,15,28,.78);border-right:4px solid #fb7185;padding:10px 16px;border-radius:4px;font-size:22px;color:#f8fafc}
#hitmark{position:fixed;top:50%;left:50%;transform:translate(-50%,-50%);color:#fb7185;font-size:26px;font-weight:bold;pointer-events:none;opacity:0;z-index:11;text-shadow:0 0 5px #000}
#dmgFlash{position:fixed;inset:0;background:radial-gradient(circle,transparent 38%,rgba(190,18,60,.72) 100%);pointer-events:none;opacity:0;z-index:9;transition:opacity 0.1s}
#flashBlind{position:fixed;inset:0;background:#f8fafc;pointer-events:none;opacity:0;z-index:14;transition:opacity 0.25s}
#overlay{position:fixed;inset:0;background:rgba(9,13,22,.88);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:14px;color:#fff;z-index:20;text-align:center;padding:16px}
#overlay h1{font-size:38px;color:#fb7185;letter-spacing:2px;text-shadow:0 2px 14px rgba(251,113,133,.4)}
#overlay p{color:#cbd5e1;font-size:14px;line-height:1.6;max-width:680px}
#btn{background:#fb7185;color:#090d16;border:none;padding:14px 44px;font-size:20px;font-weight:900;border-radius:6px;cursor:pointer;box-shadow:0 4px 18px rgba(251,113,133,.38)}
#btn:hover{background:#fda4af}
</style>
</head>
<body>
<div id="gameRoot">
<div id="err"></div>
<div id="dmgFlash"></div>
<div id="flashBlind"></div>
<div id="banner"></div>
<button id="fsBtn" type="button">TELA CHEIA [F]</button>
<div id="overlay">
  <h1>VALORANT 3D TÁTICO — 5v5</h1>
  <p><b>WASD</b>: Mover &nbsp;|&nbsp; <b>Mouse / Setas ← →</b>: Mirar &nbsp;|&nbsp; <b>Clique</b>: Atirar &nbsp;|&nbsp; <b>R</b>: Recarregar &nbsp;|&nbsp; <b>Espaço</b>: Pular &nbsp;|&nbsp; <b>F</b>: Tela Cheia<br>
  <b>Q</b>: Flash &nbsp;|&nbsp; <b>E</b>: Smoke &nbsp;|&nbsp; <b>C</b>: Dash &nbsp;|&nbsp; <i>Sem renascimento no round; se você morrer, reinicia na hora.</i></p>
  <button id="btn" type="button">JOGAR</button>
</div>
<div id="crosshair"><div class="ch" id="ch-t"></div><div class="ch" id="ch-b"></div><div class="ch" id="ch-l"></div><div class="ch" id="ch-r"></div></div>
<div id="hitmark">×</div>
<div id="hud">
  <div id="topHud">
    <span class="atkCol">ATK <span id="atkAlive">5</span></span>
    <span>| R<span id="roundNum">1</span> |</span>
    <span class="defCol"><span id="defAlive">5</span> DEF</span>
    <span style="margin-left:10px;color:#facc15;font-size:15px">ABATES: <span id="kills">0</span></span>
  </div>
  <div id="siteBadge">BOMBSITES A &amp; B</div>
  <div id="lockTip">Clique na tela para travar o mouse (ou use mouse/setas)</div>
  <div id="botLeft">✚ <span id="hp">100</span></div>
  <div id="skillsBar">
    <div class="sk ready" id="skQ"><b>[Q]</b> FLASH <span id="cdQ">PRONTO</span></div>
    <div class="sk ready" id="skE"><b>[E]</b> SMOKE <span id="cdE">PRONTO</span></div>
    <div class="sk ready" id="skC"><b>[C]</b> DASH <span id="cdC">PRONTO</span></div>
  </div>
  <div id="botRight"><span id="ammo">25</span> / <span id="reserve">75</span></div>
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
  const ov=document.getElementById("overlay"),btn=document.getElementById("btn"),hud=document.getElementById("hud"),ch=document.getElementById("crosshair"),hm=document.getElementById("hitmark");
  const killsEl=document.getElementById("kills"),hpEl=document.getElementById("hp"),ammoEl=document.getElementById("ammo"),resEl=document.getElementById("reserve");
  const atkAliveEl=document.getElementById("atkAlive"),defAliveEl=document.getElementById("defAlive"),roundEl=document.getElementById("roundNum");
  const banner=document.getElementById("banner"),dmgFlash=document.getElementById("dmgFlash"),flashBlind=document.getElementById("flashBlind"),lockTip=document.getElementById("lockTip");
  const skQ=document.getElementById("skQ"),skE=document.getElementById("skE"),skC=document.getElementById("skC");
  const cdQ=document.getElementById("cdQ"),cdE=document.getElementById("cdE"),cdC=document.getElementById("cdC");

  function getViewportSize(){
    const vw=root.clientWidth||window.innerWidth||900;
    const vh=root.clientHeight||window.innerHeight||600;
    return {vw,vh};
  }

  function resizeViewport(){
    const {vw,vh}=getViewportSize();
    camera.aspect=vw/vh;
    camera.updateProjectionMatrix();
    renderer.setSize(vw,vh);
  }

  function lockScreenAndPointer(){
    try{
      if(!document.fullscreenElement&&root.requestFullscreen){
        const r=root.requestFullscreen();
        if(r&&r.catch)r.catch(()=>{});
      }
    }catch(e){}
    try{
      if(renderer.domElement.requestPointerLock){
        const p=renderer.domElement.requestPointerLock();
        if(p&&p.catch)p.catch(()=>{});
      }
    }catch(e){}
  }

  function makeFloorTex(){
    const c=document.createElement("canvas");c.width=256;c.height=256;const x=c.getContext("2d");
    x.fillStyle="#283142";x.fillRect(0,0,256,256);
    x.strokeStyle="rgba(148,163,184,0.12)";x.lineWidth=2;
    for(let i=0;i<=256;i+=32){
      x.beginPath();x.moveTo(i,0);x.lineTo(i,256);x.stroke();
      x.beginPath();x.moveTo(0,i);x.lineTo(256,i);x.stroke();
    }
    for(let i=0;i<3000;i++){
      x.fillStyle=`rgba(255,255,255,${Math.random()*0.04})`;
      x.fillRect(Math.random()*256,Math.random()*256,2,2);
    }
    const t=new THREE.CanvasTexture(c);t.wrapS=t.wrapT=THREE.RepeatWrapping;t.repeat.set(18,18);return t;
  }

  function makeWallTex(){
    const c=document.createElement("canvas");c.width=256;c.height=256;const x=c.getContext("2d");
    x.fillStyle="#3a4559";x.fillRect(0,0,256,256);
    x.fillStyle="rgba(251,113,133,0.14)";x.fillRect(0,212,256,14);
    x.strokeStyle="rgba(15,23,42,0.45)";x.lineWidth=3;
    for(let y=0;y<256;y+=64){x.beginPath();x.moveTo(0,y);x.lineTo(256,y);x.stroke();}
    for(let xx=0;xx<256;xx+=64){x.beginPath();x.moveTo(xx,0);x.lineTo(xx,256);x.stroke();}
    const t=new THREE.CanvasTexture(c);t.wrapS=t.wrapT=THREE.RepeatWrapping;t.repeat.set(3,1);return t;
  }

  const scene=new THREE.Scene();
  scene.background=new THREE.Color(0x131c2e);
  scene.fog=new THREE.FogExp2(0x182236,0.012);

  const {vw,vh}=getViewportSize();
  const camera=new THREE.PerspectiveCamera(76,vw/vh,0.1,180);
  const renderer=new THREE.WebGLRenderer({antialias:true});
  renderer.setSize(vw,vh);
  renderer.shadowMap.enabled=true;
  renderer.shadowMap.type=THREE.PCFSoftShadowMap;
  root.appendChild(renderer.domElement);

  scene.add(new THREE.HemisphereLight(0xcbd5e1,0x1e293b,0.95));
  const dirLight=new THREE.DirectionalLight(0xffe4e6,1.1);
  dirLight.position.set(24,42,20);dirLight.castShadow=true;
  dirLight.shadow.mapSize.width=1024;dirLight.shadow.mapSize.height=1024;
  dirLight.shadow.camera.left=-45;dirLight.shadow.camera.right=45;
  dirLight.shadow.camera.top=45;dirLight.shadow.camera.bottom=-45;
  scene.add(dirLight);

  const floorTex=makeFloorTex(),wallTex=makeWallTex();
  const floorMat=new THREE.MeshStandardMaterial({map:floorTex,roughness:0.85});
  const wallMat=new THREE.MeshStandardMaterial({map:wallTex,roughness:0.75});
  const coverMat=new THREE.MeshStandardMaterial({color:0x475569,roughness:0.65,metalness:0.25});

  const floor=new THREE.Mesh(new THREE.PlaneGeometry(84,84),floorMat);
  floor.rotation.x=-Math.PI/2;floor.receiveShadow=true;scene.add(floor);

  function addSiteZone(x,z,colorHex){
    const ring=new THREE.Mesh(new THREE.RingGeometry(4.2,4.6,32),new THREE.MeshBasicMaterial({color:colorHex,side:THREE.DoubleSide}));
    ring.rotation.x=-Math.PI/2;ring.position.set(x,0.03,z);scene.add(ring);
    const core=new THREE.Mesh(new THREE.BoxGeometry(0.7,0.35,0.7),new THREE.MeshStandardMaterial({color:colorHex,emissive:colorHex,emissiveIntensity:0.45}));
    core.position.set(x,0.18,z);scene.add(core);
  }
  addSiteZone(-22,-20,0xfb7185);
  addSiteZone(22,-20,0x2dd4bf);

  const colliders=[],worldMeshes=[floor];
  function addBox(x,y,z,bw,bh,bd,mat){
    const m=new THREE.Mesh(new THREE.BoxGeometry(bw,bh,bd),mat);
    m.position.set(x,y,z);m.castShadow=true;m.receiveShadow=true;scene.add(m);
    worldMeshes.push(m);
    colliders.push({minX:x-bw/2-0.6,maxX:x+bw/2+0.6,minZ:z-bd/2-0.6,maxZ:z+bd/2+0.6});
  }
  addBox(0,3.5,-42,84,7,2,wallMat);addBox(0,3.5,42,84,7,2,wallMat);
  addBox(-42,3.5,0,2,7,84,wallMat);addBox(42,3.5,0,2,7,84,wallMat);
  addBox(0,3,0,3,6,18,wallMat);
  addBox(-14,3,-12,2,6,14,wallMat);
  addBox(14,3,-12,2,6,14,wallMat);
  addBox(-22,1.1,-14,2.4,2.2,1.2,coverMat);
  addBox(-27,1.1,-24,1.2,2.2,2.4,coverMat);
  addBox(22,1.1,-14,2.4,2.2,1.2,coverMat);
  addBox(27,1.1,-24,1.2,2.2,2.4,coverMat);
  addBox(-6,1.1,14,2.4,2.2,1.4,coverMat);
  addBox(6,1.1,14,2.4,2.2,1.4,coverMat);
  addBox(0,1.1,-26,3.2,2.2,1.4,coverMat);

  const gun=new THREE.Group();
  const frameMat=new THREE.MeshStandardMaterial({color:0x1e293b,metalness:0.75,roughness:0.3});
  const accentMat=new THREE.MeshStandardMaterial({color:0xfb7185,roughness:0.45});
  const gBody=new THREE.Mesh(new THREE.BoxGeometry(0.085,0.12,0.56),frameMat);
  const gAccent=new THREE.Mesh(new THREE.BoxGeometry(0.09,0.035,0.24),accentMat);gAccent.position.set(0,0.05,-0.06);
  const gBarrel=new THREE.Mesh(new THREE.CylinderGeometry(0.015,0.015,0.34,8),frameMat);gBarrel.rotation.x=Math.PI/2;gBarrel.position.set(0,0.035,-0.44);
  const gFlash=new THREE.Mesh(new THREE.SphereGeometry(0.1,6,6),new THREE.MeshBasicMaterial({color:0xfef08a}));gFlash.position.set(0,0.035,-0.64);gFlash.visible=false;
  gun.add(gBody,gAccent,gBarrel,gFlash);
  gun.position.set(0.3,-0.26,-0.52);camera.add(gun);scene.add(camera);

  let bots=[],tracers=[],particles=[],bloodDecals=[],flashes=[],smokes=[];
  let kills=0,hp=100,ammo=25,reserve=75,reloading=false,playing=false,lastShot=0,recoil=0;
  let yaw=0,pitch=0,vy=0,onGround=true,keys={},lastMX=null,lastMY=null,locked=false,round=1,roundResetting=false,walkT=0;
  let cd={q:0,e:0,c:0},dashTimer=0,dashDirX=0,dashDirZ=0;

  const AudioCtx=window.AudioContext||window.webkitAudioContext;let actx=null;
  function sfx(freq,dur,type="triangle",vol=0.15){
    try{
      if(!actx)actx=new AudioCtx();if(actx.state==="suspended")actx.resume();
      const n=actx.currentTime,o=actx.createOscillator(),g=actx.createGain();
      o.type=type;o.frequency.setValueAtTime(freq,n);
      o.frequency.exponentialRampToValueAtTime(Math.max(55,freq*0.4),n+dur);
      g.gain.setValueAtTime(vol,n);g.gain.exponentialRampToValueAtTime(0.008,n+dur);
      o.connect(g);g.connect(actx.destination);o.start(n);o.stop(n+dur);
    }catch(e){}
  }
  function gunSfx(vol=0.28){
    try{
      if(!actx)actx=new AudioCtx();if(actx.state==="suspended")actx.resume();
      const n=actx.currentTime,b=actx.createBuffer(1,actx.sampleRate*0.09,actx.sampleRate),d=b.getChannelData(0);
      for(let i=0;i<d.length;i++)d[i]=(Math.random()*2-1)*Math.exp(-i/(d.length/3));
      const s=actx.createBufferSource();s.buffer=b;
      const g=actx.createGain();g.gain.setValueAtTime(vol,n);g.gain.exponentialRampToValueAtTime(0.01,n+0.09);
      s.connect(g);g.connect(actx.destination);s.start(n);
    }catch(e){}
  }

  function spawnParticles(pos,color,count=12,spd=5){
    const mat=new THREE.MeshBasicMaterial({color});
    for(let i=0;i<count;i++){
      const p=new THREE.Mesh(new THREE.BoxGeometry(0.08,0.08,0.08),mat);
      p.position.copy(pos);scene.add(p);
      particles.push({mesh:p,vx:(Math.random()-0.5)*spd,vy:1.2+Math.random()*3.2,vz:(Math.random()-0.5)*spd,life:0.35+Math.random()*0.25});
    }
  }
  function spawnBloodPool(x,z){
    const m=new THREE.Mesh(new THREE.CircleGeometry(0.8,12),new THREE.MeshBasicMaterial({color:0x7f1d1d,transparent:true,opacity:0.88,depthWrite:false}));
    m.rotation.x=-Math.PI/2;m.position.set(x,0.025,z);scene.add(m);bloodDecals.push(m);
  }
  function addTracer(from,to,color){
    const line=new THREE.Line(new THREE.BufferGeometry().setFromPoints([from,to]),new THREE.LineBasicMaterial({color}));
    scene.add(line);tracers.push({line,life:0.065});
  }
  function showBanner(text,ms=1300){
    banner.textContent=text;banner.style.display="block";setTimeout(()=>banner.style.display="none",ms);
  }

  function castFlash(){
    if(!playing||cd.q>0||roundResetting)return;
    cd.q=8;sfx(780,0.14,"sine",0.16);
    const dir=new THREE.Vector3(0,0,-1).applyEuler(new THREE.Euler(pitch,yaw,0,"YXZ")).normalize();
    const orb=new THREE.Mesh(new THREE.SphereGeometry(0.14,8,8),new THREE.MeshBasicMaterial({color:0xfef08a}));
    orb.position.copy(camera.position).addScaledVector(dir,0.8);
    scene.add(orb);
    flashes.push({mesh:orb,vel:dir.multiplyScalar(24),life:0.55});
  }
  function castSmoke(){
    if(!playing||cd.e>0||roundResetting)return;
    cd.e=11;sfx(220,0.22,"triangle",0.14);
    const dir=new THREE.Vector3(-Math.sin(yaw),0,-Math.cos(yaw)).normalize();
    const pos=camera.position.clone().addScaledVector(dir,12);pos.y=1.8;
    const sm=new THREE.Mesh(new THREE.SphereGeometry(3.4,14,14),new THREE.MeshStandardMaterial({color:0x94a3b8,roughness:1,transparent:true,opacity:0.82}));
    sm.position.copy(pos);scene.add(sm);
    smokes.push({mesh:sm,life:7.5});
  }
  function castDash(){
    if(!playing||cd.c>0||roundResetting)return;
    cd.c=5;sfx(520,0.12,"sawtooth",0.14);
    const fx=-Math.sin(yaw),fz=-Math.cos(yaw),rx=Math.cos(yaw),rz=-Math.sin(yaw);
    let dx=0,dz=0;
    if(keys["w"]){dx+=fx;dz+=fz;}if(keys["s"]){dx-=fx;dz-=fz;}
    if(keys["d"]){dx+=rx;dz+=rz;}if(keys["a"]){dx-=rx;dz-=rz;}
    if(Math.hypot(dx,dz)===0){dx=fx;dz=fz;}
    const l=Math.hypot(dx,dz);dashDirX=dx/l;dashDirZ=dz/l;dashTimer=0.18;
  }

  function createAgent(team,x,z){
    const g=new THREE.Group();
    const isATK=team==="ATK";
    const armor=new THREE.MeshStandardMaterial({color:isATK?0x9f1239:0x0f766e,roughness:0.65});
    const suit=new THREE.MeshStandardMaterial({color:0x1e293b,roughness:0.8});
    const headMat=new THREE.MeshStandardMaterial({color:isATK?0xfda4af:0x99f6e4,roughness:0.55});
    const torso=new THREE.Mesh(new THREE.BoxGeometry(0.72,0.96,0.42),armor);torso.position.y=1.35;torso.castShadow=true;
    const head=new THREE.Mesh(new THREE.BoxGeometry(0.42,0.42,0.42),headMat);head.position.y=2.12;head.castShadow=true;
    const legL=new THREE.Mesh(new THREE.BoxGeometry(0.28,0.82,0.3),suit);legL.position.set(-0.2,0.41,0);legL.castShadow=true;
    const legR=new THREE.Mesh(new THREE.BoxGeometry(0.28,0.82,0.3),suit);legR.position.set(0.2,0.41,0);legR.castShadow=true;
    const rifle=new THREE.Mesh(new THREE.BoxGeometry(0.08,0.11,0.72),suit);rifle.position.set(0.42,1.4,0.48);
    g.add(torso,head,legL,legR,rifle);
    g.position.set(x,0,z);scene.add(g);
    return {team,mesh:g,torso,head,legL,legR,hp:100,alive:true,blindTimer:0,dir:Math.random()*Math.PI*2,spd:3.3+Math.random()*1.3,moveT:0,fireCd:0.8+Math.random()*1.1,phase:Math.random()*6};
  }

  function updateAliveHUD(){
    const atkA=1+bots.filter(b=>b.team==="ATK"&&b.alive).length;
    const defA=bots.filter(b=>b.team==="DEF"&&b.alive).length;
    atkAliveEl.textContent=atkA;defAliveEl.textContent=defA;roundEl.textContent=round;
    if(defA===0&&!roundResetting){
      roundResetting=true;round++;
      showBanner("ROUND VENCIDO (ATK) — Próximo Round...",1400);
      setTimeout(()=>resetRound(),1400);
    }
  }

  function resetRound(msg){
    bots.forEach(b=>scene.remove(b.mesh));bots=[];
    tracers.forEach(t=>scene.remove(t.line));tracers=[];
    particles.forEach(p=>scene.remove(p.mesh));particles=[];
    bloodDecals.forEach(d=>scene.remove(d));bloodDecals=[];
    flashes.forEach(f=>scene.remove(f.mesh));flashes=[];
    smokes.forEach(s=>scene.remove(s.mesh));smokes=[];
    hp=100;ammo=25;reserve=75;reloading=false;cd={q:0,e:0,c:0};dashTimer=0;
    hpEl.textContent=hp;ammoEl.textContent=ammo;resEl.textContent=reserve;
    gun.rotation.x=0;camera.position.set(0,1.75,30);yaw=0;pitch=0;vy=0;onGround=true;
    [[-8,30],[-4,30],[4,30],[8,30]].forEach(p=>bots.push(createAgent("ATK",p[0],p[1])));
    [[-22,-22],[-16,-20],[0,-18],[16,-20],[22,-22]].forEach(p=>bots.push(createAgent("DEF",p[0],p[1])));
    roundResetting=false;updateAliveHUD();
    if(msg)showBanner(msg,950);
  }

  function reload(){
    if(reloading||ammo===25||reserve<=0)return;
    reloading=true;gun.rotation.x=-0.55;
    setTimeout(()=>{
      const take=Math.min(25-ammo,reserve);
      ammo+=take;reserve-=take;ammoEl.textContent=ammo;resEl.textContent=reserve;
      gun.rotation.x=0;reloading=false;
    },850);
  }

  const raycaster=new THREE.Raycaster();
  function shoot(){
    const now=performance.now();
    if(!playing||reloading||ammo<=0||now-lastShot<115||roundResetting)return;
    lastShot=now;ammo--;ammoEl.textContent=ammo;if(ammo===0)reload();
    gunSfx(0.3);recoil=0.13;gFlash.visible=true;setTimeout(()=>gFlash.visible=false,45);
    raycaster.setFromCamera(new THREE.Vector2(0,0),camera);
    const targets=[];bots.filter(b=>b.team==="DEF"&&b.alive).forEach(b=>targets.push(b.head,b.torso));
    const hits=raycaster.intersectObjects(targets);
    if(hits.length>0){
      const obj=hits[0].object,pt=hits[0].point;
      const bot=bots.find(b=>b.head===obj||b.torso===obj);
      if(bot){
        sfx(430,0.06,"triangle",0.18);
        spawnParticles(pt,0xe11d48,obj===bot.head?22:14,5.5);
        bot.hp-=(obj===bot.head?120:36);
        hm.style.opacity=1;setTimeout(()=>hm.style.opacity=0,115);
        if(bot.hp<=0){
          bot.alive=false;spawnBloodPool(bot.mesh.position.x,bot.mesh.position.z);
          scene.remove(bot.mesh);kills++;killsEl.textContent=kills;updateAliveHUD();
        }
      }
    }else{
      const wHits=raycaster.intersectObjects(worldMeshes);
      if(wHits.length>0)spawnParticles(wHits[0].point,0x94a3b8,6,3);
    }
  }

  btn.addEventListener("click",function(){
    playing=true;ov.style.display="none";hud.style.display="block";ch.style.display="block";
    lastMX=null;lastMY=null;resetRound("ROUND 1");lockScreenAndPointer();resizeViewport();window.focus();
  });
  fsBtn.addEventListener("click",function(){
    lockScreenAndPointer();resizeViewport();window.focus();
  });
  document.addEventListener("pointerlockchange",function(){
    locked=document.pointerLockElement===renderer.domElement;
    lockTip.style.display=(playing&&!locked)?"block":"none";
  });
  document.addEventListener("fullscreenchange",resizeViewport);
  document.addEventListener("mousemove",function(e){
    if(!playing)return;
    if(locked){yaw-=e.movementX*0.0024;pitch=Math.max(-1.35,Math.min(1.35,pitch-e.movementY*0.0024));}
    else{
      if(lastMX!==null){yaw-=(e.clientX-lastMX)*0.0045;pitch=Math.max(-1.35,Math.min(1.35,pitch-(e.clientY-lastMY)*0.0038));}
      lastMX=e.clientX;lastMY=e.clientY;
    }
  });
  document.addEventListener("mousedown",function(e){
    if(!playing||e.target===fsBtn)return;
    if(!locked)lockScreenAndPointer();
    if(e.button===0)shoot();
  });
  document.addEventListener("keydown",function(e){
    const k=e.key.toLowerCase();keys[k]=true;
    if(["arrowleft","arrowright","arrowup","arrowdown"," "].includes(k))e.preventDefault();
    if(k==="f")lockScreenAndPointer();
    if(k==="r")reload();
    if(k==="q")castFlash();
    if(k==="e")castSmoke();
    if(k==="c")castDash();
    if(k===" "&&onGround&&playing){vy=8.2;onGround=false;}
    if(k==="escape"&&playing&&!document.fullscreenElement){playing=false;ov.style.display="flex";hud.style.display="none";ch.style.display="none";lockTip.style.display="none";}
  });
  document.addEventListener("keyup",function(e){keys[e.key.toLowerCase()]=false;});
  window.addEventListener("resize",resizeViewport);

  let prev=performance.now();
  function animate(now){
    requestAnimationFrame(animate);
    const dt=Math.min((now-prev)/1000,0.05);prev=now;

    tracers.forEach(t=>{t.life-=dt;if(t.life<=0)scene.remove(t.line);});
    tracers=tracers.filter(t=>t.life>0);

    particles.forEach(p=>{
      p.life-=dt;p.vy-=14*dt;
      p.mesh.position.x+=p.vx*dt;p.mesh.position.y+=p.vy*dt;p.mesh.position.z+=p.vz*dt;
      if(p.mesh.position.y<0.04){p.mesh.position.y=0.04;p.vx*=0.3;p.vz*=0.3;}
      if(p.life<=0)scene.remove(p.mesh);
    });
    particles=particles.filter(p=>p.life>0);

    smokes.forEach(s=>{s.life-=dt;if(s.life<=0)scene.remove(s.mesh);});
    smokes=smokes.filter(s=>s.life>0);

    flashes.forEach(f=>{
      f.life-=dt;f.mesh.position.addScaledVector(f.vel,dt);
      if(f.life<=0){
        const pos=f.mesh.position.clone();scene.remove(f.mesh);
        if(camera.position.distanceTo(pos)<16){flashBlind.style.opacity=0.92;setTimeout(()=>flashBlind.style.opacity=0,650);}
        bots.forEach(b=>{if(b.alive&&b.team==="DEF"&&b.mesh.position.distanceTo(pos)<16)b.blindTimer=2.5;});
      }
    });
    flashes=flashes.filter(f=>f.life>0);

    if(playing&&!roundResetting){
      ["q","e","c"].forEach(k=>{
        cd[k]=Math.max(0,cd[k]-dt);
        const el=k==="q"?cdQ:(k==="e"?cdE:cdC);
        const box=k==="q"?skQ:(k==="e"?skE:skC);
        if(cd[k]>0){el.textContent=cd[k].toFixed(1)+"s";box.classList.remove("ready");}
        else{el.textContent="PRONTO";box.classList.add("ready");}
      });

      if(keys["arrowleft"])yaw+=2.4*dt;if(keys["arrowright"])yaw-=2.4*dt;
      camera.rotation.order="YXZ";camera.rotation.y=yaw;camera.rotation.x=pitch+recoil*0.25;
      recoil=Math.max(0,recoil-dt*1.1);

      const fx=-Math.sin(yaw),fz=-Math.cos(yaw),rx=Math.cos(yaw),rz=-Math.sin(yaw);
      let mx=0,mz=0;
      if(dashTimer>0){
        dashTimer-=dt;mx=dashDirX*24*dt;mz=dashDirZ*24*dt;
      }else{
        if(keys["w"]||keys["arrowup"]){mx+=fx;mz+=fz;}
        if(keys["s"]||keys["arrowdown"]){mx-=fx;mz-=fz;}
        if(keys["d"]){mx+=rx;mz+=rz;}if(keys["a"]){mx-=rx;mz-=rz;}
        const len=Math.hypot(mx,mz);
        if(len>0){mx=mx/len*9.2*dt;mz=mz/len*9.2*dt;walkT+=dt*10;gun.position.y=-0.26+Math.sin(walkT)*0.011;}
      }
      gun.position.z=-0.52+recoil*0.5;
      const nx=camera.position.x+mx,nz=camera.position.z+mz;
      if(!colliders.some(c=>nx>c.minX&&nx<c.maxX&&camera.position.z>c.minZ&&camera.position.z<c.maxZ))camera.position.x=nx;
      if(!colliders.some(c=>camera.position.x>c.minX&&camera.position.x<c.maxX&&nz>c.minZ&&nz<c.maxZ))camera.position.z=nz;
      vy-=22*dt;camera.position.y+=vy*dt;
      if(camera.position.y<=1.75){camera.position.y=1.75;vy=0;onGround=true;}

      bots.forEach(b=>{
        if(!b.alive)return;
        if(b.blindTimer>0)b.blindTimer=Math.max(0,b.blindTimer-dt);
        b.moveT-=dt;if(b.moveT<=0){b.dir+=Math.random()*2-1;b.moveT=1.0+Math.random()*1.5;}
        const bx=b.mesh.position.x+Math.cos(b.dir)*b.spd*dt,bz=b.mesh.position.z+Math.sin(b.dir)*b.spd*dt;
        if(Math.abs(bx)<39&&Math.abs(bz)<39&&!colliders.some(c=>bx>c.minX&&bx<c.maxX&&bz>c.minZ&&bz<c.maxZ)){
          b.mesh.position.x=bx;b.mesh.position.z=bz;b.phase+=dt*9;
          b.legL.rotation.x=Math.sin(b.phase)*0.55;b.legR.rotation.x=-Math.sin(b.phase)*0.55;
        }else b.dir+=Math.PI;

        let target=null,bestDist=Infinity,isPlayer=false;
        if(b.team==="DEF"){
          bestDist=Math.hypot(camera.position.x-b.mesh.position.x,camera.position.z-b.mesh.position.z);
          target=camera.position;isPlayer=true;
        }
        bots.forEach(o=>{
          if(!o.alive||o.team===b.team)return;
          const d=Math.hypot(o.mesh.position.x-b.mesh.position.x,o.mesh.position.z-b.mesh.position.z);
          if(d<bestDist){bestDist=d;target=o;isPlayer=false;}
        });

        if(target&&b.blindTimer<=0){
          const tx=isPlayer?target.x:target.mesh.position.x,tz=isPlayer?target.z:target.mesh.position.z;
          b.mesh.lookAt(tx,0,tz);b.fireCd-=dt;
          const blockedBySmoke=smokes.some(s=>s.mesh.position.distanceTo(b.mesh.position)<4.2||s.mesh.position.distanceTo(new THREE.Vector3(tx,1.5,tz))<4.2);
          if(!blockedBySmoke&&bestDist<45&&b.fireCd<=0){
            b.fireCd=0.85+Math.random()*0.9;
            addTracer(new THREE.Vector3(b.mesh.position.x,1.5,b.mesh.position.z),new THREE.Vector3(tx+(Math.random()-0.5)*1.1,1.4+(Math.random()-0.5)*0.5,tz+(Math.random()-0.5)*1.1),b.team==="DEF"?0xfb7185:0x2dd4bf);
            gunSfx(0.08);
            if(Math.random()<0.4){
              if(isPlayer){
                hp=Math.max(0,hp-20);hpEl.textContent=hp;
                dmgFlash.style.opacity=1;setTimeout(()=>dmgFlash.style.opacity=0,150);
                if(hp<=0){resetRound("VOCÊ CAIU! Reiniciando round...");return;}
              }else{
                spawnParticles(new THREE.Vector3(tx,1.4,tz),0xe11d48,9,4);
                target.hp-=30;
                if(target.hp<=0){target.alive=false;spawnBloodPool(tx,tz);scene.remove(target.mesh);updateAliveHUD();}
              }
            }
          }
        }
      });
    }
    renderer.render(scene,camera);
  }
  animate(performance.now());
})();
</script>
</body>
</html>"""

components.html(game_html, height=720)
