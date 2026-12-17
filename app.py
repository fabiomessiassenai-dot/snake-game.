import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="TLOU2 Subúrbio 3D | Streamlit", page_icon="🌿", layout="wide")
st.markdown(
    "<style>.block-container{padding:0!important;margin:0!important;max-width:100%!important;}#MainMenu,footer,header,[data-testid='stToolbar'],[data-testid='stDecoration'],[data-testid='stStatusWidget']{display:none!important;visibility:hidden!important;}.stApp{background:#0c1110;overflow:hidden;}</style>",
    unsafe_allow_html=True,
)

game_html = """<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8">
<style>
*{box-sizing:border-box;margin:0;padding:0;font-family:Arial,sans-serif;user-select:none}
html,body{overflow:hidden;background:#0c1110;width:100vw;height:100vh;position:fixed;inset:0}
#gameRoot{position:relative;width:100vw;height:100vh;overflow:hidden;background:#0c1110}
canvas{display:block;width:100%;height:100%;cursor:crosshair}
#err{position:fixed;top:0;left:0;right:0;background:#991b1b;color:#fff;padding:8px;font-size:13px;z-index:99;display:none}
#hud{position:fixed;inset:0;pointer-events:none;z-index:5;display:none;color:#f1f5f9;font-weight:bold;text-shadow:1px 1px 4px #000}
#topBar{position:absolute;top:14px;left:50%;transform:translateX(-50%);background:rgba(13,19,17,.84);border:1px solid rgba(163,177,138,.28);padding:8px 22px;border-radius:6px;font-size:15px;display:flex;gap:18px}
#listenTag{position:absolute;top:56px;left:50%;transform:translateX(-50%);background:rgba(217,119,6,.9);color:#090d16;padding:4px 14px;border-radius:999px;font-size:12px;display:none}
#fsBtn{position:fixed;top:14px;right:18px;pointer-events:auto;background:rgba(15,23,42,.86);color:#f8fafc;border:1px solid rgba(255,255,255,.22);padding:8px 14px;border-radius:6px;font-size:12px;cursor:pointer;z-index:16}
#fsBtn:hover{border-color:#a3b18a;color:#dad7cd}
#botLeft{position:absolute;bottom:16px;left:20px;background:rgba(13,19,17,.84);border-left:4px solid #4ade80;padding:10px 16px;border-radius:4px;font-size:20px}
#botRight{position:absolute;bottom:16px;right:20px;background:rgba(13,19,17,.84);border-right:4px solid #e09f3e;padding:10px 16px;border-radius:4px;font-size:20px}
#controlsTip{position:absolute;bottom:16px;left:50%;transform:translateX(-50%);background:rgba(13,19,17,.84);border:1px solid rgba(255,255,255,.14);padding:7px 16px;border-radius:6px;font-size:12px;color:#cbd5e1;white-space:nowrap}
#reticle{position:fixed;top:50%;left:50%;transform:translate(-50%,-50%);width:14px;height:14px;border:1.5px solid rgba(248,250,252,.88);border-radius:50%;pointer-events:none;z-index:10;display:none}
#dmgTint{position:fixed;inset:0;background:radial-gradient(circle,transparent 42%,rgba(153,27,27,.62) 100%);pointer-events:none;opacity:0;z-index:9;transition:opacity 0.12s}
#banner{position:fixed;top:36%;left:50%;transform:translate(-50%,-50%);background:rgba(11,15,14,.92);border:1px solid rgba(163,177,138,.55);color:#e9edc9;padding:14px 32px;border-radius:8px;font-size:24px;font-weight:900;pointer-events:none;z-index:15;display:none;text-align:center}
#overlay{position:fixed;inset:0;background:rgba(11,15,14,.9);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:14px;color:#f8fafc;z-index:20;text-align:center;padding:18px}
#overlay h1{font-size:34px;color:#dad7cd;letter-spacing:1.5px}
#overlay p{color:#a3b18a;font-size:14px;line-height:1.65;max-width:750px}
#btn{background:#a3b18a;color:#0c1110;border:none;padding:13px 40px;font-size:18px;font-weight:900;border-radius:6px;cursor:pointer}
#btn:hover{background:#ccd5ae}
</style>
</head>
<body>
<div id="gameRoot">
<div id="err"></div>
<div id="dmgTint"></div>
<div id="banner"></div>
<button id="fsBtn" type="button">TELA CHEIA [F]</button>
<div id="overlay">
  <h1>TLOU2 — SUBÚRBIO TOMADO PELO MUSGO</h1>
  <p>Casinhas abandonadas, vegetação densa, furtividade, Modo Escuta, Runners e Clickers em 3D.<br>
  <b>WASD</b>: Mover &nbsp;|&nbsp; <b>Mouse / Setas ← →</b>: Câmera &nbsp;|&nbsp; <b>C / Ctrl</b>: Furtivo &nbsp;|&nbsp; <b>Q</b>: Modo Escuta<br>
  <b>Botão Direito / X</b>: Mirar &nbsp;|&nbsp; <b>Clique / Espaço</b>: Atirar &nbsp;|&nbsp; <b>R</b>: Recarregar &nbsp;|&nbsp; <b>F</b>: Tela Cheia</p>
  <button id="btn" type="button">ENTRAR NA CIDADE</button>
</div>
<div id="reticle"></div>
<div id="hud">
  <div id="topBar">
    <span>INFECTADOS RESTANTES: <span id="remCount">0</span></span>
    <span>|</span>
    <span>MODO: <span id="modeLabel">EXPLORAR</span></span>
  </div>
  <div id="listenTag">MODO ESCUTA ATIVO</div>
  <div id="botLeft">✚ <span id="hpVal">100</span></div>
  <div id="controlsTip"><b>WASD</b>: Mover &nbsp;|&nbsp; <b>C</b>: Furtivo &nbsp;|&nbsp; <b>Q</b>: Modo Escuta &nbsp;|&nbsp; <b>Botão Direito</b>: Mirar &nbsp;|&nbsp; <b>Clique</b>: Atirar</div>
  <div id="botRight"><span id="ammoVal">12</span> / <span id="resVal">36</span></div>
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
  const ov=document.getElementById("overlay"),btn=document.getElementById("btn"),hud=document.getElementById("hud"),ret=document.getElementById("reticle");
  const remCount=document.getElementById("remCount"),modeLabel=document.getElementById("modeLabel"),listenTag=document.getElementById("listenTag");
  const hpVal=document.getElementById("hpVal"),ammoVal=document.getElementById("ammoVal"),resVal=document.getElementById("resVal");
  const banner=document.getElementById("banner"),dmgTint=document.getElementById("dmgTint");

  function getViewportSize(){
    return {vw:root.clientWidth||window.innerWidth||960,vh:root.clientHeight||window.innerHeight||640};
  }
  function resizeViewport(){
    const {vw,vh}=getViewportSize();
    camera.aspect=vw/vh;camera.updateProjectionMatrix();renderer.setSize(vw,vh);
  }
  function lockScreenAndPointer(){
    try{if(!document.fullscreenElement&&root.requestFullscreen){const r=root.requestFullscreen();if(r&&r.catch)r.catch(()=>{});}}catch(e){}
    try{if(renderer.domElement.requestPointerLock){const p=renderer.domElement.requestPointerLock();if(p&&p.catch)p.catch(()=>{});}}catch(e){}
  }

  // Texturas procedurais com musgo, madeira envelhecida e asfalto úmido
  function makeOvergrownRoadTex(){
    const c=document.createElement("canvas");c.width=256;c.height=256;const x=c.getContext("2d");
    x.fillStyle="#28302b";x.fillRect(0,0,256,256);
    for(let i=0;i<2600;i++){
      const r=Math.random();
      x.fillStyle=r<0.38?"rgba(68,98,52,0.34)":(r<0.7?"rgba(45,58,48,0.28)":"rgba(18,22,20,0.25)");
      x.fillRect(Math.random()*256,Math.random()*256,2+Math.random()*4,2+Math.random()*4);
    }
    x.strokeStyle="rgba(226,232,200,0.12)";x.lineWidth=4;
    x.setLineDash([18,14]);x.beginPath();x.moveTo(128,0);x.lineTo(128,256);x.stroke();x.setLineDash([]);
    const t=new THREE.CanvasTexture(c);t.wrapS=t.wrapT=THREE.RepeatWrapping;t.repeat.set(22,22);return t;
  }

  function makeMossyHouseTex(baseHex){
    const c=document.createElement("canvas");c.width=256;c.height=256;const x=c.getContext("2d");
    x.fillStyle=baseHex;x.fillRect(0,0,256,256);
    x.strokeStyle="rgba(20,24,20,0.38)";x.lineWidth=2;
    for(let y=0;y<256;y+=16){x.beginPath();x.moveTo(0,y);x.lineTo(256,y);x.stroke();}
    // Manchas de musgo e umidade subindo da base
    const grad=x.createLinearGradient(0,256,0,80);
    grad.addColorStop(0,"rgba(53,86,42,0.72)");
    grad.addColorStop(0.55,"rgba(68,98,52,0.28)");
    grad.addColorStop(1,"rgba(53,86,42,0)");
    x.fillStyle=grad;x.fillRect(0,0,256,256);
    for(let i=0;i<320;i++){
      x.fillStyle=Math.random()<0.6?"rgba(64,96,48,0.25)":"rgba(30,36,28,0.22)";
      x.fillRect(Math.random()*256,110+Math.random()*146,4+Math.random()*8,3+Math.random()*6);
    }
    return new THREE.CanvasTexture(c);
  }

  const scene=new THREE.Scene();
  scene.background=new THREE.Color(0x283631);
  scene.fog=new THREE.FogExp2(0x2b3a34,0.013);

  const {vw,vh}=getViewportSize();
  const camera=new THREE.PerspectiveCamera(64,vw/vh,0.1,170);
  const renderer=new THREE.WebGLRenderer({antialias:true});
  renderer.setSize(vw,vh);
  renderer.shadowMap.enabled=true;
  renderer.shadowMap.type=THREE.PCFSoftShadowMap;
  renderer.toneMapping=THREE.ACESFilmicToneMapping;
  renderer.toneMappingExposure=1.05;
  root.appendChild(renderer.domElement);

  scene.add(new THREE.HemisphereLight(0xb7c9b0,0x1a221c,0.92));
  const sun=new THREE.DirectionalLight(0xe6edd8,1.15);
  sun.position.set(24,38,20);sun.castShadow=true;
  sun.shadow.mapSize.width=1024;sun.shadow.mapSize.height=1024;
  sun.shadow.camera.left=-48;sun.shadow.camera.right=48;
  sun.shadow.camera.top=48;sun.shadow.camera.bottom=-48;
  scene.add(sun);

  const roadTex=makeOvergrownRoadTex();
  const ground=new THREE.Mesh(
    new THREE.PlaneGeometry(96,96),
    new THREE.MeshStandardMaterial({map:roadTex,bumpMap:roadTex,bumpScale:0.06,roughness:0.9})
  );
  ground.rotation.x=-Math.PI/2;ground.receiveShadow=true;scene.add(ground);

  const roofMat=new THREE.MeshStandardMaterial({color:0x36413b,roughness:0.88});
  const winMat=new THREE.MeshStandardMaterial({color:0x11181c,roughness:0.25,metalness:0.4});
  const mossBushMat=new THREE.MeshStandardMaterial({color:0x3b6332,roughness:0.9});
  const vineMat=new THREE.MeshStandardMaterial({color:0x4b773c,roughness:0.85});
  const boxes=[];

  function addCollider(x,z,bw,bd){
    boxes.push({minX:x-bw/2,maxX:x+bw/2,minZ:z-bd/2,maxZ:z+bd/2});
  }

  // Casinhas abandonadas com musgo e telhado inclinado (estilo subúrbio de Seattle)
  function addAbandonedHouse(x,z,wHouse,hHouse,dHouse,woodColor,rotY=0){
    const house=new THREE.Group();
    const wallMat=new THREE.MeshStandardMaterial({
      map:makeMossyHouseTex(woodColor),
      bumpMap:makeMossyHouseTex(woodColor),
      bumpScale:0.05,
      roughness:0.88
    });
    const body=new THREE.Mesh(new THREE.BoxGeometry(wHouse,hHouse,dHouse),wallMat);
    body.position.y=hHouse/2;body.castShadow=true;body.receiveShadow=true;house.add(body);

    const roof=new THREE.Mesh(new THREE.ConeGeometry(Math.max(wHouse,dHouse)*0.76,2.1,4),roofMat);
    roof.rotation.y=Math.PI/4;
    roof.position.y=hHouse+1.05;roof.castShadow=true;house.add(roof);

    // Janelas escuras na frente
    [-wHouse*0.24,wHouse*0.24].forEach(wx=>{
      const win=new THREE.Mesh(new THREE.BoxGeometry(1.15,1.25,0.16),winMat);
      win.position.set(wx,hHouse*0.56,dHouse/2+0.04);house.add(win);
    });

    // Vegetação/musgo encostado na casa
    const ivy1=new THREE.Mesh(new THREE.DodecahedronGeometry(1.45,1),vineMat);
    ivy1.position.set(-wHouse*0.42,1.1,dHouse/2+0.35);ivy1.castShadow=true;house.add(ivy1);
    const ivy2=new THREE.Mesh(new THREE.DodecahedronGeometry(1.15,1),mossBushMat);
    ivy2.position.set(wHouse*0.45,0.85,dHouse/2+0.25);ivy2.castShadow=true;house.add(ivy2);

    house.position.set(x,0,z);
    house.rotation.y=rotY;
    scene.add(house);

    const cos=Math.abs(Math.cos(rotY)),sin=Math.abs(Math.sin(rotY));
    const effW=wHouse*cos+dHouse*sin;
    const effD=wHouse*sin+dHouse*cos;
    addCollider(x,z,effW,effD);
  }

  function addOvergrownTree(x,z,scale=1){
    const tree=new THREE.Group();
    const trunk=new THREE.Mesh(
      new THREE.CylinderGeometry(0.32*scale,0.5*scale,3.4*scale,8),
      new THREE.MeshStandardMaterial({color:0x3d3126,roughness:0.95})
    );
    trunk.position.y=1.7*scale;trunk.castShadow=true;tree.add(trunk);

    const crown=new THREE.Mesh(
      new THREE.DodecahedronGeometry(2.5*scale,1),
      new THREE.MeshStandardMaterial({color:0x365c2e,roughness:0.88})
    );
    crown.position.y=4.2*scale;crown.castShadow=true;tree.add(crown);

    tree.position.set(x,0,z);scene.add(tree);
    addCollider(x,z,1.1*scale,1.1*scale);
  }

  function addLowCover(x,z,bw,bh,bd){
    const m=new THREE.Mesh(new THREE.BoxGeometry(bw,bh,bd),mossBushMat);
    m.position.set(x,bh/2,z);m.castShadow=true;m.receiveShadow=true;scene.add(m);
    addCollider(x,z,bw,bd);
  }

  // Limites da rua tomada pela vegetação
  addLowCover(0,-46,96,6,2);addLowCover(0,46,96,6,2);
  addLowCover(-46,0,2,6,96);addLowCover(46,0,2,6,96);

  // Casinhas abandonadas ao redor da rua
  addAbandonedHouse(-24,-22,9.5,4.8,8.5,"#7f6a52",0.15);
  addAbandonedHouse(24,-20,10.0,5.2,8.5,"#6d5d4b",-0.12);
  addAbandonedHouse(-25,14,9.0,4.6,8.0,"#7a654e",0.08);
  addAbandonedHouse(25,16,9.5,5.0,8.2,"#655849",-0.18);
  addAbandonedHouse(0,-34,11.0,5.4,8.0,"#74614c",0);

  // Árvores e coberturas com musgo na rua
  addOvergrownTree(-11,-10,1.15);
  addOvergrownTree(12,-8,1.05);
  addOvergrownTree(-10,18,1.2);
  addOvergrownTree(11,20,1.0);
  addLowCover(-5,8,3.6,1.15,1.4);
  addLowCover(6,-14,4.0,1.2,1.5);

  // Personagem em 3ª pessoa inspirado na Ellie (jaqueta oliva, mochila, cabelo castanho-avermelhado)
  const playerGroup=new THREE.Group();
  const oliveJacket=new THREE.Mesh(new THREE.BoxGeometry(0.62,0.88,0.34),new THREE.MeshStandardMaterial({color:0x4b5d3b,roughness:0.82}));
  oliveJacket.position.y=1.24;oliveJacket.castShadow=true;
  const backpack=new THREE.Mesh(new THREE.BoxGeometry(0.46,0.62,0.22),new THREE.MeshStandardMaterial({color:0x5c4632,roughness:0.9}));
  backpack.position.set(0,1.3,-0.26);backpack.castShadow=true;
  const ellieHead=new THREE.Mesh(new THREE.BoxGeometry(0.34,0.36,0.34),new THREE.MeshStandardMaterial({color:0xe2bba0,roughness:0.68}));
  ellieHead.position.y=1.9;ellieHead.castShadow=true;
  const hairMat=new THREE.MeshStandardMaterial({color:0x6e3524,roughness:0.85});
  const hairTop=new THREE.Mesh(new THREE.BoxGeometry(0.37,0.16,0.37),hairMat);hairTop.position.set(0,2.06,-0.02);
  const hairBack=new THREE.Mesh(new THREE.BoxGeometry(0.36,0.28,0.14),hairMat);hairBack.position.set(0,1.9,-0.16);
  const legL=new THREE.Mesh(new THREE.BoxGeometry(0.22,0.78,0.24),new THREE.MeshStandardMaterial({color:0x232931,roughness:0.88}));
  legL.position.set(-0.16,0.39,0);
  const legR=new THREE.Mesh(new THREE.BoxGeometry(0.22,0.78,0.24),new THREE.MeshStandardMaterial({color:0x232931,roughness:0.88}));
  legR.position.set(0.16,0.39,0);
  const sidearm=new THREE.Mesh(new THREE.BoxGeometry(0.07,0.09,0.46),new THREE.MeshStandardMaterial({color:0x181c20,metalness:0.7,roughness:0.35}));
  sidearm.position.set(0.32,1.28,0.3);
  playerGroup.add(oliveJacket,backpack,ellieHead,hairTop,hairBack,legL,legR,sidearm);
  scene.add(playerGroup);

  let infected=[];
  let hp=100,ammo=12,reserve=36,reloading=false,playing=false,roundOver=false,aiming=false,stealth=false,listenMode=false;
  let px=0,pz=28,py=0,yaw=0,pitch=0.14,walkPhase=0,lastShot=0;
  let keys={},lastMX=null,lastMY=null,locked=false;

  const AudioCtx=window.AudioContext||window.webkitAudioContext;let actx=null;
  function sfx(freq,dur,type="triangle",vol=0.14){
    try{
      if(!actx)actx=new AudioCtx();if(actx.state==="suspended")actx.resume();
      const n=actx.currentTime,o=actx.createOscillator(),g=actx.createGain();
      o.type=type;o.frequency.setValueAtTime(freq,n);
      o.frequency.exponentialRampToValueAtTime(Math.max(55,freq*0.4),n+dur);
      g.gain.setValueAtTime(vol,n);g.gain.exponentialRampToValueAtTime(0.008,n+dur);
      o.connect(g);g.connect(actx.destination);o.start(n);o.stop(n+dur);
    }catch(e){}
  }

  function showBanner(msg,ms=1400){
    banner.innerHTML=msg;banner.style.display="block";
    setTimeout(()=>banner.style.display="none",ms);
  }

  // Infectados inspirados em Runner (curvado/rápido) e Clicker (placas fúngicas no rosto/crânio)
  function createInfected(kind,x,z){
    const isClicker=kind==="clicker";
    const g=new THREE.Group();
    const skinMat=new THREE.MeshStandardMaterial({color:isClicker?0x685c52:0x756a5d,roughness:0.86,emissive:0x000000});
    const tornMat=new THREE.MeshStandardMaterial({color:isClicker?0x382e28:0x323b34,roughness:0.92,emissive:0x000000});

    const torso=new THREE.Mesh(new THREE.BoxGeometry(0.68,0.92,0.38),tornMat);
    torso.position.set(0,1.22,0.06);torso.rotation.x=isClicker?0.18:0.28;torso.castShadow=true;

    const head=new THREE.Mesh(new THREE.BoxGeometry(0.38,0.38,0.38),skinMat);
    head.position.set(0,1.88,0.22);head.castShadow=true;

    const legL=new THREE.Mesh(new THREE.BoxGeometry(0.22,0.78,0.24),tornMat);legL.position.set(-0.18,0.39,0);
    const legR=new THREE.Mesh(new THREE.BoxGeometry(0.22,0.78,0.24),tornMat);legR.position.set(0.18,0.39,0);

    const armL=new THREE.Mesh(new THREE.BoxGeometry(0.18,0.68,0.18),skinMat);
    armL.position.set(-0.42,1.24,0.32);armL.rotation.x=-0.55;
    const armR=new THREE.Mesh(new THREE.BoxGeometry(0.18,0.68,0.18),skinMat);
    armR.position.set(0.42,1.24,0.32);armR.rotation.x=-0.55;

    g.add(torso,head,legL,legR,armL,armR);
    const mats=[skinMat,tornMat];

    if(isClicker){
      const fungusMat=new THREE.MeshStandardMaterial({color:0x9c6644,roughness:0.78,emissive:0x000000});
      mats.push(fungusMat);
      const plates=[
        [0,2.08,0.26,0.48,0.24,0.44],
        [0.16,1.94,0.36,0.24,0.22,0.24],
        [-0.15,1.96,0.35,0.22,0.2,0.22],
        [0.04,1.86,0.41,0.26,0.18,0.18]
      ];
      plates.forEach(p=>{
        const f=new THREE.Mesh(new THREE.DodecahedronGeometry(p[3]*0.65,0),fungusMat);
        f.scale.set(p[3]/0.65,p[4]/0.65,p[5]/0.65);
        f.position.set(p[0],p[1],p[2]);f.castShadow=true;g.add(f);
      });
    }

    g.position.set(x,0,z);scene.add(g);
    return {
      kind,mesh:g,legL,legR,x,z,hp:isClicker?120:65,alive:true,
      alerted:false,dir:Math.random()*Math.PI*2,moveT:0.8,phase:Math.random()*6,atkCd:1.0,mats
    };
  }

  function updateInfectedCount(){
    const alive=infected.filter(i=>i.alive).length;
    remCount.textContent=alive;
    if(playing&&!roundOver&&alive===0){
      roundOver=true;
      showBanner("RUA SEGURA — Próxima Ondada...",1400);
      setTimeout(()=>resetEncounter(),1400);
    }
  }

  function resetEncounter(msg){
    infected.forEach(i=>scene.remove(i.mesh));infected=[];
    hp=100;ammo=12;reserve=36;reloading=false;roundOver=false;aiming=false;stealth=false;
    hpVal.textContent=hp;ammoVal.textContent=ammo;resVal.textContent=reserve;
    px=0;pz=28;py=0;yaw=0;pitch=0.14;
    const spawns=[
      ["runner",-16,-18],["runner",16,-16],["runner",-6,-28],
      ["clicker",5,-26],["clicker",-18,6],["clicker",18,6]
    ];
    spawns.forEach(s=>infected.push(createInfected(s[0],s[1],s[2])));
    updateInfectedCount();
    if(msg)showBanner(msg,1200);
  }

  function canOccupy(x,z,r=0.48){
    for(let i=0;i<boxes.length;i++){
      const b=boxes[i];
      if(x+r>b.minX&&x-r<b.maxX&&z+r>b.minZ&&z-r<b.maxZ)return false;
    }
    return true;
  }

  function reload(){
    if(reloading||ammo===12||reserve<=0)return;
    reloading=true;
    setTimeout(()=>{
      const take=Math.min(12-ammo,reserve);
      ammo+=take;reserve-=take;ammoVal.textContent=ammo;resVal.textContent=reserve;
      reloading=false;
    },800);
  }

  const raycaster=new THREE.Raycaster();
  function fireWeapon(){
    const now=performance.now();
    if(!playing||roundOver||reloading||ammo<=0||now-lastShot<190)return;
    lastShot=now;ammo--;ammoVal.textContent=ammo;if(ammo===0)reload();
    sfx(210,0.11,"sawtooth",0.22);

    infected.forEach(inf=>{
      if(inf.alive&&Math.hypot(inf.x-px,inf.z-pz)<40)inf.alerted=true;
    });

    raycaster.setFromCamera(new THREE.Vector2(0,0),camera);
    const targets=[];infected.filter(i=>i.alive).forEach(i=>targets.push(i.mesh));
    const hits=raycaster.intersectObjects(targets,true);
    if(hits.length>0){
      const hitObj=hits[0].object;
      const inf=infected.find(i=>i.alive&&(i.mesh===hitObj||hitObj.parent===i.mesh));
      if(inf){
        inf.hp-=45;inf.alerted=true;
        sfx(390,0.06,"triangle",0.15);
        if(inf.hp<=0){
          inf.alive=false;scene.remove(inf.mesh);updateInfectedCount();
        }
      }
    }
  }

  btn.addEventListener("click",function(){
    playing=true;ov.style.display="none";hud.style.display="block";ret.style.display="block";
    lastMX=null;lastMY=null;resetEncounter("HILLCREST — FURTIVIDADE ATIVA");
    lockScreenAndPointer();resizeViewport();window.focus();
  });
  fsBtn.addEventListener("click",function(){lockScreenAndPointer();resizeViewport();window.focus();});
  document.addEventListener("pointerlockchange",function(){locked=document.pointerLockElement===renderer.domElement;});
  document.addEventListener("fullscreenchange",resizeViewport);
  document.addEventListener("contextmenu",function(e){e.preventDefault();});
  document.addEventListener("mousemove",function(e){
    if(!playing)return;
    if(locked){yaw-=e.movementX*0.0022;pitch=Math.max(-0.55,Math.min(0.75,pitch+e.movementY*0.002));}
    else{
      if(lastMX!==null){yaw-=(e.clientX-lastMX)*0.004;pitch=Math.max(-0.55,Math.min(0.75,pitch+(e.clientY-lastMY)*0.0032));}
      lastMX=e.clientX;lastMY=e.clientY;
    }
  });
  document.addEventListener("mousedown",function(e){
    if(!playing||e.target===fsBtn)return;
    if(!locked)lockScreenAndPointer();
    if(e.button===0)fireWeapon();
    if(e.button===2)aiming=true;
  });
  document.addEventListener("mouseup",function(e){if(e.button===2)aiming=false;});
  document.addEventListener("keydown",function(e){
    const k=e.key.toLowerCase();keys[k]=true;
    if(["arrowleft","arrowright","arrowup","arrowdown"," "].includes(k))e.preventDefault();
    if(k==="f")lockScreenAndPointer();
    if(k==="c"||k==="control")stealth=true;
    if(k==="x")aiming=true;
    if(k==="q"){listenMode=!listenMode;listenTag.style.display=listenMode?"block":"none";}
    if(k==="r")reload();
    if(k===" "&&playing)fireWeapon();
    if(k==="escape"&&playing&&!document.fullscreenElement){playing=false;ov.style.display="flex";hud.style.display="none";ret.style.display="none";}
  });
  document.addEventListener("keyup",function(e){
    const k=e.key.toLowerCase();keys[k]=false;
    if(k==="c"||k==="control"){if(!keys["c"]&&!keys["control"])stealth=false;}
    if(k==="x")aiming=false;
  });
  window.addEventListener("resize",resizeViewport);

  let prev=performance.now();
  function animate(now){
    requestAnimationFrame(animate);
    const dt=Math.min((now-prev)/1000,0.05);prev=now;

    if(playing&&!roundOver){
      if(keys["arrowleft"])yaw+=2.1*dt;
      if(keys["arrowright"])yaw-=2.1*dt;

      const fx=-Math.sin(yaw),fz=-Math.cos(yaw),rx=Math.cos(yaw),rz=-Math.sin(yaw);
      let mx=0,mz=0;
      if(keys["w"]||keys["arrowup"]){mx+=fx;mz+=fz;}
      if(keys["s"]||keys["arrowdown"]){mx-=fx;mz-=fz;}
      if(keys["d"]){mx+=rx;mz+=rz;}
      if(keys["a"]){mx-=rx;mz-=rz;}
      const len=Math.hypot(mx,mz);
      const speed=stealth?3.4:7.2;
      if(len>0){
        mx=(mx/len)*speed*dt;mz=(mz/len)*speed*dt;
        walkPhase+=dt*(stealth?6:11);
      }

      if(canOccupy(px+mx,pz))px+=mx;
      if(canOccupy(px,pz+mz))pz+=mz;

      playerGroup.position.set(px,py,pz);
      playerGroup.rotation.y=yaw;
      playerGroup.scale.y=stealth?0.74:1.0;
      legL.rotation.x=Math.sin(walkPhase)*0.5;
      legR.rotation.x=-Math.sin(walkPhase)*0.5;

      modeLabel.textContent=aiming?"MIRANDO":(stealth?"FURTIVO":"MOVENDO");
      camera.fov+=((aiming?46:64)-camera.fov)*Math.min(1,dt*12);
      camera.updateProjectionMatrix();

      const camDist=aiming?2.6:4.8;
      const sideOffset=aiming?0.95:0.55;
      const targetCamX=px - fx*camDist + rx*sideOffset;
      const targetCamY=py + (stealth?1.52:2.22) + Math.sin(pitch)*1.4;
      const targetCamZ=pz - fz*camDist + rz*sideOffset;
      camera.position.lerp(new THREE.Vector3(targetCamX,targetCamY,targetCamZ),Math.min(1,dt*14));
      camera.lookAt(px + fx*8 + rx*sideOffset, py + 1.52 - Math.sin(pitch)*2.2, pz + fz*8 + rz*sideOffset);

      scene.background.setHex(listenMode?0x111f1b:0x283631);
      infected.forEach(inf=>{
        if(!inf.alive)return;
        const dx=px-inf.x,dz=pz-inf.z;
        const dist=Math.hypot(dx,dz)||1;
        const detectRange=stealth?5.2:15.5;
        if(dist<detectRange)inf.alerted=true;

        inf.mats.forEach(m=>{
          m.emissive.setHex(listenMode?0xd97706:0x000000);
          m.emissiveIntensity=listenMode?0.75:0;
        });

        let moveDx=Math.cos(inf.dir),moveDz=Math.sin(inf.dir);
        let spd=inf.kind==="clicker"?3.2:4.5;
        if(inf.alerted){
          moveDx=dx/dist;moveDz=dz/dist;
          spd=inf.kind==="clicker"?5.4:6.6;
        }else{
          inf.moveT-=dt;
          if(inf.moveT<=0){inf.dir+=Math.random()*1.8-0.9;inf.moveT=1.2+Math.random()*1.4;}
        }

        const nx=inf.x+moveDx*spd*dt,nz=inf.z+moveDz*spd*dt;
        if(canOccupy(nx,inf.z))inf.x=nx; else inf.dir+=1.35;
        if(canOccupy(inf.x,nz))inf.z=nz; else inf.dir+=1.35;

        inf.phase+=dt*(inf.alerted?13:7);
        inf.legL.rotation.x=Math.sin(inf.phase)*0.6;
        inf.legR.rotation.x=-Math.sin(inf.phase)*0.6;
        inf.mesh.position.set(inf.x,0,inf.z);
        inf.mesh.lookAt(inf.x+moveDx,0,inf.z+moveDz);

        inf.atkCd-=dt;
        if(dist<1.55&&inf.atkCd<=0){
          inf.atkCd=1.0;
          hp=Math.max(0,hp-(inf.kind==="clicker"?35:18));
          hpVal.textContent=hp;
          dmgTint.style.opacity=1;setTimeout(()=>dmgTint.style.opacity=0,140);
          sfx(150,0.18,"sawtooth",0.2);
          if(hp<=0){
            roundOver=true;
            showBanner("VOCÊ FOI ALCANÇADO! Reiniciando...",1400);
            setTimeout(()=>resetEncounter("NOVO ENCONTRO"),1400);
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
