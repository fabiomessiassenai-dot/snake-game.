import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="CS 3D Realista 5v5", page_icon="🎯", layout="wide")
st.markdown("<style>.block-container{padding:0.5rem 1rem;max-width:1200px;}#MainMenu,footer,header{visibility:hidden;}.stApp{background:#0b0c0f;}</style>", unsafe_allow_html=True)

game_html = """<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8">
<style>
*{box-sizing:border-box;margin:0;padding:0;font-family:Arial,sans-serif;user-select:none}
html,body{overflow:hidden;background:#000;width:100%;height:620px;position:relative}
canvas{display:block;width:100%;height:100%;cursor:crosshair}
#err{position:fixed;top:0;left:0;right:0;background:#b91c1c;color:#fff;padding:8px;font-size:13px;z-index:99;display:none}
#crosshair{position:fixed;top:50%;left:50%;transform:translate(-50%,-50%);pointer-events:none;z-index:10;display:none}
.ch{position:absolute;background:#22ff66;box-shadow:0 0 3px #000}
#ch-t{width:2px;height:9px;left:-1px;top:-13px}
#ch-b{width:2px;height:9px;left:-1px;top:4px}
#ch-l{width:9px;height:2px;top:-1px;left:-13px}
#ch-r{width:9px;height:2px;top:-1px;left:4px}
#hud{position:fixed;inset:0;pointer-events:none;z-index:5;display:none;color:#fff;font-weight:bold;text-shadow:1px 1px 4px #000}
#topHud{position:absolute;top:14px;left:50%;transform:translateX(-50%);background:rgba(10,12,16,.78);border:1px solid rgba(255,255,255,.15);padding:8px 22px;border-radius:6px;font-size:18px;display:flex;gap:18px;align-items:center}
.ctCol{color:#38bdf8}.trCol{color:#f87171}
#lockTip{position:absolute;top:60px;left:50%;transform:translateX(-50%);background:rgba(0,0,0,.6);padding:4px 12px;border-radius:4px;font-size:12px;color:#e5e7eb;display:none}
#banner{position:fixed;top:38%;left:50%;transform:translate(-50%,-50%);background:rgba(0,0,0,.84);padding:14px 36px;border-radius:8px;font-size:28px;font-weight:bold;color:#facc15;pointer-events:none;z-index:15;display:none;border:1px solid rgba(250,204,21,.45)}
#botLeft{position:absolute;bottom:18px;left:22px;background:rgba(10,12,16,.75);border-left:4px solid #4ade80;padding:10px 18px;border-radius:4px;font-size:24px;color:#4ade80}
#botRight{position:absolute;bottom:18px;right:22px;background:rgba(10,12,16,.75);border-right:4px solid #facc15;padding:10px 18px;border-radius:4px;font-size:24px;color:#facc15}
#hitmark{position:fixed;top:50%;left:50%;transform:translate(-50%,-50%);color:#ff2222;font-size:26px;font-weight:bold;pointer-events:none;opacity:0;z-index:11;text-shadow:0 0 5px #000}
#dmgFlash{position:fixed;inset:0;background:radial-gradient(circle,transparent 38%,rgba(190,10,10,.72) 100%);pointer-events:none;opacity:0;z-index:9;transition:opacity 0.1s}
#overlay{position:fixed;inset:0;background:rgba(8,10,14,.86);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:14px;color:#fff;z-index:20;text-align:center}
#overlay h1{font-size:38px;color:#f59e0b;letter-spacing:2px;text-shadow:0 2px 12px rgba(245,158,11,.45)}
#overlay p{color:#d1d5db;font-size:15px;line-height:1.5}
#btn{background:#f59e0b;color:#111;border:none;padding:14px 44px;font-size:20px;font-weight:bold;border-radius:6px;cursor:pointer;box-shadow:0 4px 16px rgba(245,158,11,.35)}
#btn:hover{background:#fbbf24}
</style>
</head>
<body>
<div id="err"></div>
<div id="dmgFlash"></div>
<div id="banner"></div>
<div id="overlay">
  <h1>CS 3D REALISTA — 5v5</h1>
  <p><b>WASD</b>: Mover &nbsp;|&nbsp; <b>Mouse (travado)</b>: Mirar &nbsp;|&nbsp; <b>Clique</b>: Atirar &nbsp;|&nbsp; <b>R</b>: Recarregar &nbsp;|&nbsp; <b>Espaço</b>: Pular<br><small>Pressione ESC para destravar o mouse</small></p>
  <button id="btn" type="button">JOGAR</button>
</div>
<div id="crosshair"><div class="ch" id="ch-t"></div><div class="ch" id="ch-b"></div><div class="ch" id="ch-l"></div><div class="ch" id="ch-r"></div></div>
<div id="hitmark">×</div>
<div id="hud">
  <div id="topHud">
    <span class="ctCol">CT <span id="ctAlive">5</span></span>
    <span>| R<span id="roundNum">1</span> |</span>
    <span class="trCol"><span id="trAlive">5</span> TR</span>
    <span style="margin-left:10px;color:#facc15;font-size:15px">KILLS: <span id="kills">0</span></span>
  </div>
  <div id="lockTip">Clique na tela para travar o mouse</div>
  <div id="botLeft">✚ <span id="hp">100</span></div>
  <div id="botRight"><span id="ammo">30</span> / <span id="reserve">90</span></div>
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

  const ov=document.getElementById("overlay"),btn=document.getElementById("btn"),hud=document.getElementById("hud"),ch=document.getElementById("crosshair"),hm=document.getElementById("hitmark");
  const killsEl=document.getElementById("kills"),hpEl=document.getElementById("hp"),ammoEl=document.getElementById("ammo"),resEl=document.getElementById("reserve");
  const ctAliveEl=document.getElementById("ctAlive"),trAliveEl=document.getElementById("trAlive"),roundEl=document.getElementById("roundNum"),banner=document.getElementById("banner"),dmgFlash=document.getElementById("dmgFlash"),lockTip=document.getElementById("lockTip");

  // --- Texturas Procedurais com Relevo (Bump Map) ---
  function makeSandTex(){
    const c=document.createElement("canvas");c.width=256;c.height=256;const x=c.getContext("2d");
    x.fillStyle="#c9ad82";x.fillRect(0,0,256,256);
    for(let i=0;i<7500;i++){
      const v=Math.random()>0.5?220:155;
      x.fillStyle=`rgba(${v},${v-25},${v-55},0.22)`;
      x.fillRect(Math.random()*256,Math.random()*256,2+Math.random()*3,2+Math.random()*3);
    }
    const t=new THREE.CanvasTexture(c);t.wrapS=t.wrapT=THREE.RepeatWrapping;t.repeat.set(18,18);return t;
  }
  function makeWallTex(){
    const c=document.createElement("canvas");c.width=256;c.height=256;const x=c.getContext("2d");
    x.fillStyle="#bfa176";x.fillRect(0,0,256,256);
    x.strokeStyle="rgba(70,52,28,0.42)";x.lineWidth=3;
    for(let y=0;y<256;y+=32){
      x.beginPath();x.moveTo(0,y);x.lineTo(256,y);x.stroke();
      const off=(y/32)%2===0?0:32;
      for(let xx=off;xx<256;xx+=64){x.beginPath();x.moveTo(xx,y);x.lineTo(xx,y+32);x.stroke();}
    }
    for(let i=0;i<2800;i++){
      x.fillStyle=`rgba(50,35,20,${Math.random()*0.15})`;
      x.fillRect(Math.random()*256,Math.random()*256,3,3);
    }
    const t=new THREE.CanvasTexture(c);t.wrapS=t.wrapT=THREE.RepeatWrapping;t.repeat.set(3,1);return t;
  }
  function makeCrateTex(){
    const c=document.createElement("canvas");c.width=128;c.height=128;const x=c.getContext("2d");
    x.fillStyle="#8a5a2b";x.fillRect(0,0,128,128);
    x.strokeStyle="#4d3014";x.lineWidth=10;x.strokeRect(5,5,118,118);
    x.lineWidth=6;x.beginPath();x.moveTo(0,0);x.lineTo(128,128);x.moveTo(128,0);x.lineTo(0,128);x.stroke();
    x.strokeStyle="rgba(25,15,5,0.4)";x.lineWidth=2;
    for(let y=16;y<128;y+=16){x.beginPath();x.moveTo(0,y);x.lineTo(128,y);x.stroke();}
    return new THREE.CanvasTexture(c);
  }

  const scene=new THREE.Scene();
  scene.background=new THREE.Color(0x7fb0dd);
  scene.fog=new THREE.FogExp2(0xd9c29f,0.013);

  const w=window.innerWidth||900,h=window.innerHeight||600;
  const camera=new THREE.PerspectiveCamera(75,w/h,0.1,180);
  const renderer=new THREE.WebGLRenderer({antialias:true});
  renderer.setSize(w,h);
  renderer.shadowMap.enabled=true;
  renderer.shadowMap.type=THREE.PCFSoftShadowMap;
  renderer.toneMapping=THREE.ACESFilmicToneMapping;
  renderer.toneMappingExposure=1.05;
  document.body.appendChild(renderer.domElement);

  // Sol visível no céu
  const sunDisc=new THREE.Mesh(new THREE.SphereGeometry(4,16,16),new THREE.MeshBasicMaterial({color:0xfff6cc}));
  sunDisc.position.set(55,65,45);scene.add(sunDisc);

  scene.add(new THREE.HemisphereLight(0xfff4d6,0x7d6548,0.85));
  const sun=new THREE.DirectionalLight(0xffe8b8,1.2);
  sun.position.set(28,45,22);sun.castShadow=true;
  sun.shadow.mapSize.width=1024;sun.shadow.mapSize.height=1024;
  sun.shadow.camera.left=-45;sun.shadow.camera.right=45;
  sun.shadow.camera.top=45;sun.shadow.camera.bottom=-45;
  scene.add(sun);

  const sandTex=makeSandTex(), wallTex=makeWallTex(), crateTex=makeCrateTex();
  const sandMat=new THREE.MeshStandardMaterial({map:sandTex,bumpMap:sandTex,bumpScale:0.06,roughness:0.96});
  const wallMat=new THREE.MeshStandardMaterial({map:wallTex,bumpMap:wallTex,bumpScale:0.12,roughness:0.92});
  const crateMat=new THREE.MeshStandardMaterial({map:crateTex,bumpMap:crateTex,bumpScale:0.08,roughness:0.82});
  const barrelMat=new THREE.MeshStandardMaterial({color:0x2f3b47,metalness:0.65,roughness:0.4});

  const floor=new THREE.Mesh(new THREE.PlaneGeometry(80,80),sandMat);
  floor.rotation.x=-Math.PI/2;floor.receiveShadow=true;scene.add(floor);

  const colliders=[],worldMeshes=[floor];
  function addBox(x,y,z,bw,bh,bd,mat){
    const m=new THREE.Mesh(new THREE.BoxGeometry(bw,bh,bd),mat);
    m.position.set(x,y,z);m.castShadow=true;m.receiveShadow=true;scene.add(m);
    worldMeshes.push(m);
    colliders.push({minX:x-bw/2-0.6,maxX:x+bw/2+0.6,minZ:z-bd/2-0.6,maxZ:z+bd/2+0.6});
  }
  function addBarrel(x,z){
    const m=new THREE.Mesh(new THREE.CylinderGeometry(0.65,0.65,1.6,12),barrelMat);
    m.position.set(x,0.8,z);m.castShadow=true;m.receiveShadow=true;scene.add(m);
    worldMeshes.push(m);
    colliders.push({minX:x-1.2,maxX:x+1.2,minZ:z-1.2,maxZ:z+1.2});
  }

  // Mapa tático estilo Dust 2
  addBox(0,3.5,-40,80,7,2,wallMat);addBox(0,3.5,40,80,7,2,wallMat);
  addBox(-40,3.5,0,2,7,80,wallMat);addBox(40,3.5,0,2,7,80,wallMat);
  addBox(-10,1.2,-12,2.4,2.4,2.4,crateMat);addBox(-10,3.5,-12,2.2,2.2,2.2,crateMat);
  addBox(12,1.2,-6,2.8,2.4,2.8,crateMat);addBox(0,2.5,-22,12,5,2,wallMat);
  addBox(-18,2.5,8,2,5,14,wallMat);addBox(18,2.5,10,12,5,2,wallMat);
  addBox(4,1.2,10,2.4,2.4,2.4,crateMat);addBox(-6,1.2,18,2.6,2.4,2.6,crateMat);
  addBox(-24,1.2,-20,2.6,2.4,2.6,crateMat);addBox(24,1.2,-18,2.6,2.4,2.6,crateMat);
  addBox(-12,3,0,2,6,2,wallMat);addBox(12,3,0,2,6,2,wallMat);
  addBarrel(-6,-8);addBarrel(8,14);addBarrel(15,-14);addBarrel(-20,2);

  // AK-47 detalhada em 1ª pessoa
  const gun=new THREE.Group();
  const metal=new THREE.MeshStandardMaterial({color:0x1b2024,metalness:0.8,roughness:0.32});
  const wood=new THREE.MeshStandardMaterial({color:0x6e3d1e,roughness:0.68});
  const body=new THREE.Mesh(new THREE.BoxGeometry(0.09,0.13,0.52),metal);
  const stock=new THREE.Mesh(new THREE.BoxGeometry(0.08,0.12,0.28),wood);stock.position.set(0,-0.02,0.36);
  const grip=new THREE.Mesh(new THREE.BoxGeometry(0.06,0.18,0.08),wood);grip.position.set(0,-0.12,0.12);grip.rotation.x=0.3;
  const mag=new THREE.Mesh(new THREE.BoxGeometry(0.06,0.22,0.09),metal);mag.position.set(0,-0.14,-0.06);mag.rotation.x=-0.25;
  const handguard=new THREE.Mesh(new THREE.BoxGeometry(0.085,0.1,0.26),wood);handguard.position.set(0,0.01,-0.32);
  const barrel=new THREE.Mesh(new THREE.CylinderGeometry(0.016,0.016,0.34,8),metal);barrel.rotation.x=Math.PI/2;barrel.position.set(0,0.04,-0.52);
  const sight=new THREE.Mesh(new THREE.BoxGeometry(0.015,0.045,0.02),metal);sight.position.set(0,0.085,-0.62);
  const flash=new THREE.Mesh(new THREE.SphereGeometry(0.11,6,6),new THREE.MeshBasicMaterial({color:0xffdd33}));flash.position.set(0,0.04,-0.74);flash.visible=false;
  gun.add(body,stock,grip,mag,handguard,barrel,sight,flash);
  gun.position.set(0.3,-0.27,-0.52);camera.add(gun);scene.add(camera);

  let bots=[],tracers=[],particles=[],bloodDecals=[];
  let kills=0,hp=100,ammo=30,reserve=90,reloading=false,playing=false,lastShot=0,recoil=0;
  let yaw=0,pitch=0,vy=0,onGround=true,keys={},lastMX=null,lastMY=null,locked=false,round=1,roundResetting=false,walkT=0;

  const AudioCtx=window.AudioContext||window.webkitAudioContext;let actx=null;
  function shootSfx(vol=0.28){
    try{
      if(!actx)actx=new AudioCtx();if(actx.state==="suspended")actx.resume();
      const n=actx.currentTime,b=actx.createBuffer(1,actx.sampleRate*0.11,actx.sampleRate),d=b.getChannelData(0);
      for(let i=0;i<d.length;i++)d[i]=(Math.random()*2-1)*Math.exp(-i/(d.length/3.5));
      const s=actx.createBufferSource();s.buffer=b;
      const f=actx.createBiquadFilter();f.type="lowpass";f.frequency.setValueAtTime(1600,n);
      const g=actx.createGain();g.gain.setValueAtTime(vol,n);g.gain.exponentialRampToValueAtTime(0.01,n+0.11);
      s.connect(f);f.connect(g);g.connect(actx.destination);s.start(n);
    }catch(e){}
  }
  function hitSfx(){
    try{
      if(!actx)actx=new AudioCtx();if(actx.state==="suspended")actx.resume();
      const n=actx.currentTime,o=actx.createOscillator(),g=actx.createGain();
      o.type="triangle";o.frequency.setValueAtTime(420,n);o.frequency.exponentialRampToValueAtTime(160,n+0.06);
      g.gain.setValueAtTime(0.2,n);g.gain.exponentialRampToValueAtTime(0.01,n+0.07);
      o.connect(g);g.connect(actx.destination);o.start(n);o.stop(n+0.07);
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
    for(let i=0;i<4;i++){
      const r=i===0?0.85:0.25+Math.random()*0.3;
      const ox=i===0?0:(Math.random()-0.5)*1.2,oz=i===0?0:(Math.random()-0.5)*1.2;
      const m=new THREE.Mesh(new THREE.CircleGeometry(r,12),new THREE.MeshBasicMaterial({color:i===0?0x6e1010:0x8f1515,transparent:true,opacity:0.9,depthWrite:false}));
      m.rotation.x=-Math.PI/2;m.position.set(x+ox,0.03+i*0.002,z+oz);scene.add(m);bloodDecals.push(m);
    }
  }

  function showBanner(text,ms=1300){
    banner.textContent=text;banner.style.display="block";setTimeout(()=>banner.style.display="none",ms);
  }
  function addTracer(from,to,color){
    const line=new THREE.Line(new THREE.BufferGeometry().setFromPoints([from,to]),new THREE.LineBasicMaterial({color}));
    scene.add(line);tracers.push({line,life:0.065});
  }

  function createBot(team,x,z){
    const g=new THREE.Group();
    const isTR=team==="TR";
    const shirt=new THREE.MeshStandardMaterial({color:isTR?0x7f1d1d:0x1e3a8a,roughness:0.8});
    const vest=new THREE.MeshStandardMaterial({color:isTR?0x3b2f2f:0x1e293b,roughness:0.9});
    const skin=new THREE.MeshStandardMaterial({color:0xe8be94,roughness:0.7});
    const pants=new THREE.MeshStandardMaterial({color:isTR?0x4b5563:0x27303f,roughness:0.9});
    const helm=new THREE.MeshStandardMaterial({color:isTR?0x1f2937:0x0f172a,roughness:0.55});

    const torso=new THREE.Mesh(new THREE.BoxGeometry(0.72,0.95,0.42),vest);torso.position.y=1.35;torso.castShadow=true;
    const head=new THREE.Mesh(new THREE.BoxGeometry(0.42,0.42,0.42),isTR?skin:helm);head.position.y=2.12;head.castShadow=true;
    const cap=new THREE.Mesh(new THREE.BoxGeometry(0.47,0.18,0.47),isTR?new THREE.MeshStandardMaterial({color:0x111}):helm);cap.position.y=2.28;
    const legL=new THREE.Mesh(new THREE.BoxGeometry(0.28,0.82,0.3),pants);legL.position.set(-0.2,0.41,0);legL.castShadow=true;
    const legR=new THREE.Mesh(new THREE.BoxGeometry(0.28,0.82,0.3),pants);legR.position.set(0.2,0.41,0);legR.castShadow=true;
    const armL=new THREE.Mesh(new THREE.BoxGeometry(0.22,0.68,0.24),shirt);armL.position.set(-0.48,1.38,0.18);armL.rotation.x=-0.7;
    const armR=new THREE.Mesh(new THREE.BoxGeometry(0.22,0.68,0.24),shirt);armR.position.set(0.48,1.38,0.22);armR.rotation.x=-1.1;
    const bGun=new THREE.Mesh(new THREE.BoxGeometry(0.08,0.12,0.75),metal);bGun.position.set(0.46,1.42,0.52);

    g.add(torso,head,cap,legL,legR,armL,armR,bGun);
    g.position.set(x,0,z);scene.add(g);
    return {team,mesh:g,torso,head,legL,legR,hp:100,alive:true,dir:Math.random()*Math.PI*2,spd:3.1+Math.random()*1.4,moveT:0,fireCd:0.8+Math.random()*1.2,phase:Math.random()*6};
  }

  function updateAliveHUD(){
    const ctA=1+bots.filter(b=>b.team==="CT"&&b.alive).length;
    const trA=bots.filter(b=>b.team==="TR"&&b.alive).length;
    ctAliveEl.textContent=ctA;trAliveEl.textContent=trA;roundEl.textContent=round;
    if(trA===0&&!roundResetting){
      roundResetting=true;round++;
      showBanner("VITÓRIA CT! Próximo Round...",1400);
      setTimeout(()=>resetRound(),1400);
    }
  }

  function resetRound(msg){
    bots.forEach(b=>scene.remove(b.mesh));bots=[];
    tracers.forEach(t=>scene.remove(t.line));tracers=[];
    particles.forEach(p=>scene.remove(p.mesh));particles=[];
    bloodDecals.forEach(d=>scene.remove(d));bloodDecals=[];
    hp=100;ammo=30;reserve=90;reloading=false;
    hpEl.textContent=hp;ammoEl.textContent=ammo;resEl.textContent=reserve;
    gun.rotation.x=0;camera.position.set(0,1.75,28);yaw=0;pitch=0;vy=0;onGround=true;
    [[-8,28],[-4,28],[4,28],[8,28]].forEach(p=>bots.push(createBot("CT",p[0],p[1])));
    [[-10,-28],[-5,-28],[0,-28],[5,-28],[10,-28]].forEach(p=>bots.push(createBot("TR",p[0],p[1])));
    roundResetting=false;updateAliveHUD();
    if(msg)showBanner(msg,950);
  }

  function reload(){
    if(reloading||ammo===30||reserve<=0)return;
    reloading=true;gun.rotation.x=-0.6;
    setTimeout(()=>{
      const take=Math.min(30-ammo,reserve);
      ammo+=take;reserve-=take;ammoEl.textContent=ammo;resEl.textContent=reserve;
      gun.rotation.x=0;reloading=false;
    },900);
  }

  function tryLockPointer(){
    try{
      if(renderer.domElement.requestPointerLock){
        const p=renderer.domElement.requestPointerLock();
        if(p&&p.catch)p.catch(()=>{});
      }
    }catch(e){}
  }

  const raycaster=new THREE.Raycaster();
  function shoot(){
    const now=performance.now();
    if(!playing||reloading||ammo<=0||now-lastShot<110||roundResetting)return;
    lastShot=now;ammo--;ammoEl.textContent=ammo;if(ammo===0)reload();
    shootSfx(0.32);recoil=0.14;flash.visible=true;setTimeout(()=>flash.visible=false,45);
    raycaster.setFromCamera(new THREE.Vector2(0,0),camera);
    const botTargets=[];bots.filter(b=>b.team==="TR"&&b.alive).forEach(b=>botTargets.push(b.head,b.torso));
    const bHits=raycaster.intersectObjects(botTargets);
    if(bHits.length>0){
      const obj=bHits[0].object,pt=bHits[0].point;
      const bot=bots.find(b=>b.head===obj||b.torso===obj);
      if(bot){
        hitSfx();
        spawnParticles(pt,0xb91c1c,obj===bot.head?22:14,5.5);
        bot.hp-=(obj===bot.head?100:34);
        hm.style.opacity=1;setTimeout(()=>hm.style.opacity=0,120);
        if(bot.hp<=0){
          bot.alive=false;spawnBloodPool(bot.mesh.position.x,bot.mesh.position.z);
          scene.remove(bot.mesh);kills++;killsEl.textContent=kills;updateAliveHUD();
        }
      }
    }else{
      const wHits=raycaster.intersectObjects(worldMeshes);
      if(wHits.length>0)spawnParticles(wHits[0].point,0xe5c99b,6,3);
    }
  }

  btn.addEventListener("click",function(){
    playing=true;ov.style.display="none";hud.style.display="block";ch.style.display="block";
    lastMX=null;lastMY=null;resetRound("ROUND 1");tryLockPointer();window.focus();
  });

  document.addEventListener("pointerlockchange",function(){
    locked=document.pointerLockElement===renderer.domElement;
    lockTip.style.display=(playing&&!locked)?"block":"none";
  });

  document.addEventListener("mousemove",function(e){
    if(!playing)return;
    if(locked){
      yaw-=e.movementX*0.0024;
      pitch=Math.max(-1.35,Math.min(1.35,pitch-e.movementY*0.0024));
    }else{
      if(lastMX!==null){
        yaw-=(e.clientX-lastMX)*0.0045;
        pitch=Math.max(-1.35,Math.min(1.35,pitch-(e.clientY-lastMY)*0.0038));
      }
      lastMX=e.clientX;lastMY=e.clientY;
    }
  });

  document.addEventListener("mousedown",function(e){
    if(!playing)return;
    if(!locked)tryLockPointer();
    if(e.button===0)shoot();
  });

  document.addEventListener("keydown",function(e){
    const k=e.key.toLowerCase();keys[k]=true;
    if(k==="r")reload();
    if(k===" "&&onGround&&playing){e.preventDefault();vy=8.2;onGround=false;}
    if(k==="escape"&&playing){playing=false;ov.style.display="flex";hud.style.display="none";ch.style.display="none";lockTip.style.display="none";}
  });
  document.addEventListener("keyup",function(e){keys[e.key.toLowerCase()]=false;});
  window.addEventListener("resize",function(){
    const nw=window.innerWidth||900,nh=window.innerHeight||600;
    camera.aspect=nw/nh;camera.updateProjectionMatrix();renderer.setSize(nw,nh);
  });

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

    if(playing&&!roundResetting){
      if(keys["arrowleft"])yaw+=2.4*dt;if(keys["arrowright"])yaw-=2.4*dt;
      camera.rotation.order="YXZ";camera.rotation.y=yaw;camera.rotation.x=pitch+recoil*0.25;
      recoil=Math.max(0,recoil-dt*1.1);
      const fx=-Math.sin(yaw),fz=-Math.cos(yaw),rx=Math.cos(yaw),rz=-Math.sin(yaw);
      let mx=0,mz=0;
      if(keys["w"]||keys["arrowup"]){mx+=fx;mz+=fz;}
      if(keys["s"]||keys["arrowdown"]){mx-=fx;mz-=fz;}
      if(keys["d"]){mx+=rx;mz+=rz;}if(keys["a"]){mx-=rx;mz-=rz;}
      const len=Math.hypot(mx,mz);
      if(len>0){mx=mx/len*9*dt;mz=mz/len*9*dt;walkT+=dt*10;gun.position.y=-0.27+Math.sin(walkT)*0.012;}
      gun.position.z=-0.52+recoil*0.55;
      const nx=camera.position.x+mx,nz=camera.position.z+mz;
      if(!colliders.some(c=>nx>c.minX&&nx<c.maxX&&camera.position.z>c.minZ&&camera.position.z<c.maxZ))camera.position.x=nx;
      if(!colliders.some(c=>camera.position.x>c.minX&&camera.position.x<c.maxX&&nz>c.minZ&&nz<c.maxZ))camera.position.z=nz;
      vy-=22*dt;camera.position.y+=vy*dt;
      if(camera.position.y<=1.75){camera.position.y=1.75;vy=0;onGround=true;}

      bots.forEach(b=>{
        if(!b.alive)return;
        b.moveT-=dt;if(b.moveT<=0){b.dir+=Math.random()*2-1;b.moveT=1.0+Math.random()*1.5;}
        const bx=b.mesh.position.x+Math.cos(b.dir)*b.spd*dt,bz=b.mesh.position.z+Math.sin(b.dir)*b.spd*dt;
        if(Math.abs(bx)<37&&Math.abs(bz)<37&&!colliders.some(c=>bx>c.minX&&bx<c.maxX&&bz>c.minZ&&bz<c.maxZ)){
          b.mesh.position.x=bx;b.mesh.position.z=bz;b.phase+=dt*9;
          b.legL.rotation.x=Math.sin(b.phase)*0.55;b.legR.rotation.x=-Math.sin(b.phase)*0.55;
        }else b.dir+=Math.PI;

        let target=null,bestDist=Infinity,isPlayer=false;
        if(b.team==="TR"){
          bestDist=Math.hypot(camera.position.x-b.mesh.position.x,camera.position.z-b.mesh.position.z);
          target=camera.position;isPlayer=true;
        }
        bots.forEach(o=>{
          if(!o.alive||o.team===b.team)return;
          const d=Math.hypot(o.mesh.position.x-b.mesh.position.x,o.mesh.position.z-b.mesh.position.z);
          if(d<bestDist){bestDist=d;target=o;isPlayer=false;}
        });

        if(target){
          const tx=isPlayer?target.x:target.mesh.position.x,tz=isPlayer?target.z:target.mesh.position.z;
          b.mesh.lookAt(tx,0,tz);b.fireCd-=dt;
          if(bestDist<45&&b.fireCd<=0){
            b.fireCd=0.85+Math.random()*0.9;
            addTracer(new THREE.Vector3(b.mesh.position.x,1.5,b.mesh.position.z),new THREE.Vector3(tx+(Math.random()-0.5)*1.1,1.4+(Math.random()-0.5)*0.5,tz+(Math.random()-0.5)*1.1),b.team==="TR"?0xff4444:0x38bdf8);
            shootSfx(0.09);
            if(Math.random()<0.42){
              if(isPlayer){
                hp=Math.max(0,hp-18);hpEl.textContent=hp;
                dmgFlash.style.opacity=1;setTimeout(()=>dmgFlash.style.opacity=0,150);
                if(hp<=0){resetRound("VOCÊ MORREU! Reiniciando...");return;}
              }else{
                spawnParticles(new THREE.Vector3(tx,1.4,tz),0xb91c1c,9,4);
                target.hp-=28;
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

components.html(game_html, height=640)
