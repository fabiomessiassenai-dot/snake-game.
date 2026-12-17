import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="TLOU2 Subúrbio 3D | Armas e Corpo a Corpo", page_icon="🌿", layout="wide")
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
#botRight{position:absolute;bottom:16px;right:20px;background:rgba(13,19,17,.84);border-right:4px solid #e09f3e;padding:10px 16px;border-radius:4px;font-size:18px;text-align:right}
#controlsTip{position:absolute;bottom:16px;left:50%;transform:translateX(-50%);background:rgba(13,19,17,.84);border:1px solid rgba(255,255,255,.14);padding:7px 16px;border-radius:6px;font-size:12px;color:#cbd5e1;white-space:nowrap}
#reticle{position:fixed;top:50%;left:50%;transform:translate(-50%,-50%);width:14px;height:14px;border:1.5px solid rgba(248,250,252,.88);border-radius:50%;pointer-events:none;z-index:10;display:none}
#dmgTint{position:fixed;inset:0;background:radial-gradient(circle,transparent 42%,rgba(153,27,27,.62) 100%);pointer-events:none;opacity:0;z-index:9;transition:opacity 0.12s}
#banner{position:fixed;top:36%;left:50%;transform:translate(-50%,-50%);background:rgba(11,15,14,.92);border:1px solid rgba(163,177,138,.55);color:#e9edc9;padding:14px 32px;border-radius:8px;font-size:24px;font-weight:900;pointer-events:none;z-index:15;display:none;text-align:center}
#overlay{position:fixed;inset:0;background:rgba(11,15,14,.9);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:14px;color:#f8fafc;z-index:20;text-align:center;padding:18px}
#overlay h1{font-size:34px;color:#dad7cd;letter-spacing:1.5px}
#overlay p{color:#a3b18a;font-size:14px;line-height:1.65;max-width:780px}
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
  <p><b>1</b>: Pistola &nbsp;|&nbsp; <b>2</b>: Rifle de Caça &nbsp;|&nbsp; <b>3</b>: Faca / Corpo a Corpo (ataque furtivo por trás em <b>C</b>)<br>
  <b>WASD</b>: Mover &nbsp;|&nbsp; <b>Mouse / Setas ← →</b>: Câmera &nbsp;|&nbsp; <b>Q</b>: Modo Escuta &nbsp;|&nbsp; <b>Botão Direito</b>: Mirar &nbsp;|&nbsp; <b>Clique</b>: Atirar / Golpear</p>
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
  <div id="controlsTip"><b>1/2/3 / Scroll</b>: Armas &nbsp;|&nbsp; <b>WASD</b>: Mover &nbsp;|&nbsp; <b>C</b>: Furtivo &nbsp;|&nbsp; <b>Q</b>: Escuta &nbsp;|&nbsp; <b>Clique</b>: Atirar / Golpear</div>
  <div id="botRight"><div id="weapName">PISTOLA</div><span id="ammoVal">12</span> / <span id="resVal">36</span></div>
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
  const hpVal=document.getElementById("hpVal"),ammoVal=document.getElementById("ammoVal"),resVal=document.getElementById("resVal"),weapName=document.getElementById("weapName");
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

  function makeOvergrownRoadTex(){
    const c=document.createElement("canvas");c.width=256;c.height=256;const x=c.getContext("2d");
    x.fillStyle="#28302b";x.fillRect(0,0,256,256);
    for(let i=0;i<3000;i++){
      const r=Math.random();
      x.fillStyle=r<0.42?"rgba(68,98,52,0.36)":(r<0.72?"rgba(45,58,48,0.3)":"rgba(16,20,18,0.28)");
      x.fillRect(Math.random()*256,Math.random()*256,2+Math.random()*4,2+Math.random()*4);
    }
    x.strokeStyle="rgba(18,22,19,0.55)";x.lineWidth=1.5;
    for(let i=0;i<14;i++){
      x.beginPath();let cx=Math.random()*256,cy=Math.random()*256;x.moveTo(cx,cy);
      for(let s=0;s<4;s++){cx+=(Math.random()-0.5)*36;cy+=(Math.random()-0.5)*36;x.lineTo(cx,cy);}
      x.stroke();
    }
    const t=new THREE.CanvasTexture(c);t.wrapS=t.wrapT=THREE.RepeatWrapping;t.repeat.set(22,22);return t;
  }

  function makeMossyHouseTex(baseHex){
    const c=document.createElement("canvas");c.width=256;c.height=256;const x=c.getContext("2d");
    x.fillStyle=baseHex;x.fillRect(0,0,256,256);
    x.strokeStyle="rgba(18,22,18,0.42)";x.lineWidth=2;
    for(let y=0;y<256;y+=16){x.beginPath();x.moveTo(0,y);x.lineTo(256,y);x.stroke();}
    const grad=x.createLinearGradient(0,256,0,65);
    grad.addColorStop(0,"rgba(52,86,40,0.78)");
    grad.addColorStop(0.55,"rgba(68,98,52,0.34)");
    grad.addColorStop(1,"rgba(52,86,40,0)");
    x.fillStyle=grad;x.fillRect(0,0,256,256);
    for(let i=0;i<380;i++){
      x.fillStyle=Math.random()<0.62?"rgba(64,96,48,0.28)":"rgba(28,34,26,0.24)";
      x.fillRect(Math.random()*256,95+Math.random()*161,4+Math.random()*8,3+Math.random()*6);
    }
    return new THREE.CanvasTexture(c);
  }

  const scene=new THREE.Scene();
  scene.background=new THREE.Color(0x273530);
  scene.fog=new THREE.FogExp2(0x2a3933,0.013);

  const {vw,vh}=getViewportSize();
  const camera=new THREE.PerspectiveCamera(64,vw/vh,0.1,170);
  const renderer=new THREE.WebGLRenderer({antialias:true});
  renderer.setSize(vw,vh);
  renderer.shadowMap.enabled=true;
  renderer.shadowMap.type=THREE.PCFSoftShadowMap;
  renderer.toneMapping=THREE.ACESFilmicToneMapping;
  renderer.toneMappingExposure=1.06;
  root.appendChild(renderer.domElement);

  scene.add(new THREE.HemisphereLight(0xb7c9b0,0x1a221c,0.94));
  const sun=new THREE.DirectionalLight(0xe6edd8,1.18);
  sun.position.set(24,38,20);sun.castShadow=true;
  sun.shadow.mapSize.width=1024;sun.shadow.mapSize.height=1024;
  sun.shadow.camera.left=-48;sun.shadow.camera.right=48;
  sun.shadow.camera.top=48;sun.shadow.camera.bottom=-48;
  scene.add(sun);

  const roadTex=makeOvergrownRoadTex();
  const ground=new THREE.Mesh(
    new THREE.PlaneGeometry(96,96),
    new THREE.MeshStandardMaterial({map:roadTex,bumpMap:roadTex,bumpScale:0.07,roughness:0.9})
  );
  ground.rotation.x=-Math.PI/2;ground.receiveShadow=true;scene.add(ground);

  const roofMat=new THREE.MeshStandardMaterial({color:0x343f39,roughness:0.88});
  const trimMat=new THREE.MeshStandardMaterial({color:0x4b4237,roughness:0.86});
  const winMat=new THREE.MeshStandardMaterial({color:0x10171a,roughness:0.22,metalness:0.45});
  const mossBushMat=new THREE.MeshStandardMaterial({color:0x3b6332,roughness:0.9});
  const vineMat=new THREE.MeshStandardMaterial({color:0x4b773c,roughness:0.85});
  const boxes=[];

  function addCollider(x,z,bw,bd){
    boxes.push({minX:x-bw/2,maxX:x+bw/2,minZ:z-bd/2,maxZ:z+bd/2});
  }

  for(let i=0;i<55;i++){
    const gx=(Math.random()-0.5)*84;
    const gz=(Math.random()-0.5)*84;
    const tuft=new THREE.Mesh(
      new THREE.ConeGeometry(0.35+Math.random()*0.45,0.35+Math.random()*0.4,5),
      Math.random()<0.5?mossBushMat:vineMat
    );
    tuft.position.set(gx,0.16,gz);
    tuft.rotation.y=Math.random()*Math.PI*2;
    scene.add(tuft);
  }

  function addAbandonedHouse(x,z,wHouse,hHouse,dHouse,woodColor,rotY=0){
    const house=new THREE.Group();
    const wallMat=new THREE.MeshStandardMaterial({
      map:makeMossyHouseTex(woodColor),
      bumpMap:makeMossyHouseTex(woodColor),
      bumpScale:0.06,
      roughness:0.88
    });

    const body=new THREE.Mesh(new THREE.BoxGeometry(wHouse,hHouse,dHouse),wallMat);
    body.position.y=hHouse/2;body.castShadow=true;body.receiveShadow=true;house.add(body);

    const roof=new THREE.Mesh(new THREE.ConeGeometry(Math.max(wHouse,dHouse)*0.78,2.2,4),roofMat);
    roof.rotation.y=Math.PI/4;
    roof.position.y=hHouse+1.1;roof.castShadow=true;house.add(roof);

    const porchDepth=1.6;
    const porchFloor=new THREE.Mesh(new THREE.BoxGeometry(wHouse*0.92,0.22,porchDepth),trimMat);
    porchFloor.position.set(0,0.11,dHouse/2+porchDepth/2);porchFloor.receiveShadow=true;house.add(porchFloor);

    const porchRoof=new THREE.Mesh(new THREE.BoxGeometry(wHouse*0.95,0.18,porchDepth+0.25),roofMat);
    porchRoof.position.set(0,2.55,dHouse/2+porchDepth/2);porchRoof.castShadow=true;house.add(porchRoof);

    [-wHouse*0.4,0,wHouse*0.4].forEach(px=>{
      const post=new THREE.Mesh(new THREE.BoxGeometry(0.18,2.45,0.18),trimMat);
      post.position.set(px,1.32,dHouse/2+porchDepth-0.15);post.castShadow=true;house.add(post);
    });

    [-wHouse*0.24,wHouse*0.24].forEach(wx=>{
      const frame=new THREE.Mesh(new THREE.BoxGeometry(1.32,1.42,0.14),trimMat);
      frame.position.set(wx,hHouse*0.58,dHouse/2+0.03);house.add(frame);
      const win=new THREE.Mesh(new THREE.BoxGeometry(1.12,1.22,0.18),winMat);
      win.position.set(wx,hHouse*0.58,dHouse/2+0.04);house.add(win);
    });

    const ivy1=new THREE.Mesh(new THREE.DodecahedronGeometry(1.5,1),vineMat);
    ivy1.position.set(-wHouse*0.42,1.15,dHouse/2+0.55);ivy1.castShadow=true;house.add(ivy1);
    const ivy2=new THREE.Mesh(new THREE.DodecahedronGeometry(1.25,1),mossBushMat);
    ivy2.position.set(wHouse*0.44,0.9,dHouse/2+0.45);ivy2.castShadow=true;house.add(ivy2);

    house.position.set(x,0,z);
    house.rotation.y=rotY;
    scene.add(house);

    const cos=Math.abs(Math.cos(rotY)),sin=Math.abs(Math.sin(rotY));
    addCollider(x,z,wHouse*cos+dHouse*sin,wHouse*sin+dHouse*cos);
  }

  function addOvergrownTree(x,z,scale=1){
    const tree=new THREE.Group();
    const trunk=new THREE.Mesh(
      new THREE.CylinderGeometry(0.32*scale,0.52*scale,3.5*scale,8),
      new THREE.MeshStandardMaterial({color:0x3d3126,roughness:0.95})
    );
    trunk.position.y=1.75*scale;trunk.castShadow=true;tree.add(trunk);

    const crown1=new THREE.Mesh(new THREE.DodecahedronGeometry(2.5*scale,1),mossBushMat);
    crown1.position.y=4.2*scale;crown1.castShadow=true;tree.add(crown1);

    const crown2=new THREE.Mesh(new THREE.DodecahedronGeometry(1.85*scale,1),vineMat);
    crown2.position.set(1.1*scale,3.6*scale,0.7*scale);crown2.castShadow=true;tree.add(crown2);

    tree.position.set(x,0,z);scene.add(tree);
    addCollider(x,z,1.1*scale,1.1*scale);
  }

  function addLowCover(x,z,bw,bh,bd){
    const m=new THREE.Mesh(new THREE.BoxGeometry(bw,bh,bd),mossBushMat);
    m.position.set(x,bh/2,z);m.castShadow=true;m.receiveShadow=true;scene.add(m);
    addCollider(x,z,bw,bd);
  }

  addLowCover(0,-46,96,6,2);addLowCover(0,46,96,6,2);
  addLowCover(-46,0,2,6,96);addLowCover(46,0,2,6,96);

  addAbandonedHouse(-24,-22,9.5,4.8,8.5,"#7f6a52",0.15);
  addAbandonedHouse(24,-20,10.0,5.2,8.5,"#6d5d4b",-0.12);
  addAbandonedHouse(-25,14,9.0,4.6,8.0,"#7a654e",0.08);
  addAbandonedHouse(25,16,9.5,5.0,8.2,"#655849",-0.18);
  addAbandonedHouse(0,-34,11.0,5.4,8.0,"#74614c",0);

  addOvergrownTree(-11,-10,1.15);
  addOvergrownTree(12,-8,1.05);
  addOvergrownTree(-10,18,1.2);
  addOvergrownTree(11,20,1.0);
  addLowCover(-5,8,3.6,1.15,1.4);
  addLowCover(6,-14,4.0,1.2,1.5);

  // Personagem refeita com proporções mais naturais e camisa cinza (estilo Ellie em TLOU2)
  const playerGroup=new THREE.Group();
  const greyShirtMat=new THREE.MeshStandardMaterial({color:0x7c8280,roughness:0.84});
  const skinMat=new THREE.MeshStandardMaterial({color:0xe3bc9f,roughness:0.66});
  const hairMat=new THREE.MeshStandardMaterial({color:0x6b3222,roughness:0.85});
  const jeansMat=new THREE.MeshStandardMaterial({color:0x2b333a,roughness:0.88});
  const bootMat=new THREE.MeshStandardMaterial({color:0x2c221c,roughness:0.9});
  const packMat=new THREE.MeshStandardMaterial({color:0x5e4a38,roughness:0.9});

  const pelvis=new THREE.Mesh(new THREE.BoxGeometry(0.46,0.22,0.26),jeansMat);
  pelvis.position.y=0.84;pelvis.castShadow=true;playerGroup.add(pelvis);

  const chest=new THREE.Mesh(new THREE.BoxGeometry(0.5,0.62,0.28),greyShirtMat);
  chest.position.y=1.24;chest.castShadow=true;playerGroup.add(chest);

  const neck=new THREE.Mesh(new THREE.CylinderGeometry(0.085,0.095,0.14,8),skinMat);
  neck.position.y=1.6;playerGroup.add(neck);

  const headPivot=new THREE.Group();
  headPivot.position.set(0,1.68,0.02);
  const headMesh=new THREE.Mesh(new THREE.SphereGeometry(0.165,12,10),skinMat);
  headMesh.scale.set(0.92,1.06,0.96);headMesh.position.y=0.14;headMesh.castShadow=true;headPivot.add(headMesh);

  const hairCap=new THREE.Mesh(new THREE.SphereGeometry(0.175,12,10),hairMat);
  hairCap.scale.set(0.96,1.04,1.04);hairCap.position.set(0,0.16,-0.01);headPivot.add(hairCap);

  const bangL=new THREE.Mesh(new THREE.BoxGeometry(0.06,0.11,0.08),hairMat);
  bangL.position.set(-0.08,0.22,0.14);bangL.rotation.x=-0.2;headPivot.add(bangL);
  const bangR=new THREE.Mesh(new THREE.BoxGeometry(0.06,0.11,0.08),hairMat);
  bangR.position.set(0.08,0.22,0.14);bangR.rotation.x=-0.2;headPivot.add(bangR);

  const bun=new THREE.Mesh(new THREE.SphereGeometry(0.085,8,8),hairMat);
  bun.position.set(0,0.14,-0.17);headPivot.add(bun);
  playerGroup.add(headPivot);

  // Mochila de sobrevivência
  const pack=new THREE.Mesh(new THREE.BoxGeometry(0.38,0.52,0.18),packMat);
  pack.position.set(0,1.28,-0.22);pack.castShadow=true;playerGroup.add(pack);
  const strapL=new THREE.Mesh(new THREE.BoxGeometry(0.07,0.5,0.31),packMat);
  strapL.position.set(-0.16,1.28,-0.02);playerGroup.add(strapL);
  const strapR=new THREE.Mesh(new THREE.BoxGeometry(0.07,0.5,0.31),packMat);
  strapR.position.set(0.16,1.28,-0.02);playerGroup.add(strapR);

  // Pernas articuladas
  function makeLeg(xPos){
    const pivot=new THREE.Group();pivot.position.set(xPos,0.78,0);
    const thigh=new THREE.Mesh(new THREE.BoxGeometry(0.16,0.4,0.18),jeansMat);
    thigh.position.y=-0.2;thigh.castShadow=true;pivot.add(thigh);
    const shin=new THREE.Mesh(new THREE.BoxGeometry(0.14,0.36,0.16),jeansMat);
    shin.position.y=-0.54;shin.castShadow=true;pivot.add(shin);
    const boot=new THREE.Mesh(new THREE.BoxGeometry(0.15,0.1,0.24),bootMat);
    boot.position.set(0,-0.73,0.04);pivot.add(boot);
    playerGroup.add(pivot);return pivot;
  }
  const legL=makeLeg(-0.13),legR=makeLeg(0.13);

  // Braços articulados + modelos das 3 armas (Pistola, Rifle, Faca)
  function makeArm(xPos){
    const pivot=new THREE.Group();pivot.position.set(xPos,1.5,0);
    const sleeve=new THREE.Mesh(new THREE.BoxGeometry(0.13,0.26,0.14),greyShirtMat);
    sleeve.position.y=-0.12;sleeve.castShadow=true;pivot.add(sleeve);
    const forearm=new THREE.Mesh(new THREE.BoxGeometry(0.11,0.32,0.12),skinMat);
    forearm.position.y=-0.38;forearm.castShadow=true;pivot.add(forearm);
    return pivot;
  }
  const armL=makeArm(-0.31),armR=makeArm(0.31);
  playerGroup.add(armL,armR);

  const gunMat=new THREE.MeshStandardMaterial({color:0x1b2026,metalness:0.7,roughness:0.32});
  const woodStockMat=new THREE.MeshStandardMaterial({color:0x5b3a24,roughness:0.78});
  const bladeMat=new THREE.MeshStandardMaterial({color:0xcbd5e1,metalness:0.85,roughness:0.22});

  const pistolMesh=new THREE.Mesh(new THREE.BoxGeometry(0.055,0.08,0.26),gunMat);
  pistolMesh.position.set(0,-0.52,0.14);armR.add(pistolMesh);

  const rifleGroup=new THREE.Group();
  const rBarrel=new THREE.Mesh(new THREE.BoxGeometry(0.05,0.06,0.62),gunMat);rBarrel.position.set(0,-0.52,0.28);
  const rStock=new THREE.Mesh(new THREE.BoxGeometry(0.065,0.1,0.32),woodStockMat);rStock.position.set(0,-0.54,-0.12);
  rifleGroup.add(rBarrel,rStock);rifleGroup.visible=false;armR.add(rifleGroup);

  const knifeMesh=new THREE.Mesh(new THREE.BoxGeometry(0.03,0.05,0.28),bladeMat);
  knifeMesh.position.set(0,-0.52,0.16);knifeMesh.visible=false;armR.add(knifeMesh);

  // Clarão visível no cano da arma
  const muzzleFlash=new THREE.Mesh(
    new THREE.SphereGeometry(0.14,8,8),
    new THREE.MeshBasicMaterial({color:0xffd166,transparent:true,opacity:0.9})
  );
  muzzleFlash.visible=false;scene.add(muzzleFlash);

  scene.add(playerGroup);

  let infected=[],tracers=[];
  let hp=100,reloading=false,playing=false,roundOver=false,aiming=false,stealth=false,listenMode=false;
  let weaponIdx=0; // 0: Pistola, 1: Rifle, 2: Faca
  const weapons=[
    {name:"PISTOLA",ammo:12,maxAmmo:12,reserve:36,dmg:45,cd:210,range:46},
    {name:"RIFLE DE CAÇA",ammo:5,maxAmmo:5,reserve:15,dmg:95,cd:520,range:62},
    {name:"FACA (CORPO A CORPO)",ammo:99,maxAmmo:99,reserve:99,dmg:50,cd:340,range:2.6}
  ];
  let px=0,pz=28,py=0,yaw=0,pitch=0.14,walkPhase=0,lastShot=0,meleeSwing=0,flashTimer=0;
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

  function syncWeaponUI(){
    const w=weapons[weaponIdx];
    weapName.textContent=w.name;
    if(weaponIdx===2){ammoVal.textContent="∞";resVal.textContent="FACA";}
    else{ammoVal.textContent=w.ammo;resVal.textContent=w.reserve;}
    pistolMesh.visible=(weaponIdx===0);
    rifleGroup.visible=(weaponIdx===1);
    knifeMesh.visible=(weaponIdx===2);
  }

  function selectWeapon(idx){
    if(idx<0||idx>2||idx===weaponIdx)return;
    weaponIdx=idx;reloading=false;syncWeaponUI();
  }

  function createInfected(kind,x,z){
    const isClicker=kind==="clicker";
    const g=new THREE.Group();
    const skinMat=new THREE.MeshStandardMaterial({color:isClicker?0x685c52:0x756a5d,roughness:0.86,emissive:0x000000});
    const tornMat=new THREE.MeshStandardMaterial({color:isClicker?0x382e28:0x323b34,roughness:0.92,emissive:0x000000});

    const torso=new THREE.Mesh(new THREE.BoxGeometry(0.68,0.92,0.38),tornMat);
    torso.position.set(0,1.22,0.06);torso.rotation.x=isClicker?0.2:0.32;torso.castShadow=true;

    const head=new THREE.Mesh(new THREE.BoxGeometry(0.38,0.38,0.38),skinMat);
    head.position.set(0,1.88,0.22);head.castShadow=true;

    const legL=new THREE.Mesh(new THREE.BoxGeometry(0.22,0.78,0.24),tornMat);legL.position.set(-0.18,0.39,0);
    const legR=new THREE.Mesh(new THREE.BoxGeometry(0.22,0.78,0.24),tornMat);legR.position.set(0.18,0.39,0);

    const armL=new THREE.Mesh(new THREE.BoxGeometry(0.17,0.68,0.17),skinMat);
    armL.position.set(-0.42,1.24,0.34);armL.rotation.x=-0.65;
    const armR=new THREE.Mesh(new THREE.BoxGeometry(0.17,0.68,0.17),skinMat);
    armR.position.set(0.42,1.24,0.34);armR.rotation.x=-0.65;

    g.add(torso,head,legL,legR,armL,armR);
    const mats=[skinMat,tornMat];

    if(isClicker){
      const fungusMat=new THREE.MeshStandardMaterial({color:0x9c6644,roughness:0.78,emissive:0x000000});
      const darkFungusMat=new THREE.MeshStandardMaterial({color:0x6f452b,roughness:0.84,emissive:0x000000});
      mats.push(fungusMat,darkFungusMat);
      const plates=[
        [0,2.1,0.25,0.52,0.26,0.48,fungusMat],
        [0.18,1.95,0.36,0.26,0.22,0.24,fungusMat],
        [-0.17,1.96,0.35,0.24,0.22,0.24,fungusMat],
        [0.02,1.86,0.42,0.28,0.2,0.2,darkFungusMat],
        [-0.28,1.58,0.16,0.22,0.18,0.2,darkFungusMat],
        [0.28,1.56,0.16,0.22,0.18,0.2,darkFungusMat]
      ];
      plates.forEach(p=>{
        const f=new THREE.Mesh(new THREE.DodecahedronGeometry(p[3]*0.65,0),p[6]);
        f.scale.set(p[3]/0.65,p[4]/0.65,p[5]/0.65);
        f.position.set(p[0],p[1],p[2]);f.castShadow=true;g.add(f);
      });
    }

    g.position.set(x,0,z);scene.add(g);
    return {
      kind,mesh:g,legL,legR,armL,armR,x,z,hp:isClicker?120:65,alive:true,
      alerted:false,stunT:0,dir:Math.random()*Math.PI*2,moveT:0.8,phase:Math.random()*6,atkCd:1.0,mats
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
    tracers.forEach(t=>scene.remove(t.line));tracers=[];
    hp=100;reloading=false;roundOver=false;aiming=false;stealth=false;
    weapons[0].ammo=12;weapons[0].reserve=36;
    weapons[1].ammo=5;weapons[1].reserve=15;
    weaponIdx=0;syncWeaponUI();
    hpVal.textContent=hp;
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
    const w=weapons[weaponIdx];
    if(weaponIdx===2||reloading||w.ammo===w.maxAmmo||w.reserve<=0)return;
    reloading=true;
    setTimeout(()=>{
      const take=Math.min(w.maxAmmo-w.ammo,w.reserve);
      w.ammo+=take;w.reserve-=take;syncWeaponUI();
      reloading=false;
    },850);
  }

  function spawnShotTracer(startPos,endPos,colorHex=0xffe680){
    const pts=[startPos.clone(),endPos.clone()];
    const geo=new THREE.BufferGeometry().setFromPoints(pts);
    const mat=new THREE.LineBasicMaterial({color:colorHex,transparent:true,opacity:1});
    const line=new THREE.Line(geo,mat);
    scene.add(line);
    tracers.push({line,mat,life:0.12});
  }

  function applyDamage(inf,dmg,knockback=0.55,stun=0.45){
    inf.hp-=dmg;inf.alerted=true;inf.stunT=stun;
    const ang=Math.atan2(inf.x-px,inf.z-pz);
    const nx=inf.x+Math.sin(ang)*knockback,nz=inf.z+Math.cos(ang)*knockback;
    if(canOccupy(nx,inf.z))inf.x=nx;
    if(canOccupy(inf.x,nz))inf.z=nz;
    sfx(390,0.07,"triangle",0.16);
    if(inf.hp<=0){
      inf.alive=false;scene.remove(inf.mesh);updateInfectedCount();
    }
  }

  const raycaster=new THREE.Raycaster();
  function fireOrMelee(){
    const now=performance.now();
    const w=weapons[weaponIdx];
    if(!playing||roundOver||reloading||now-lastShot<w.cd)return;

    // Arma corpo a corpo (Faca + combate TLOU2)
    if(weaponIdx===2){
      lastShot=now;meleeSwing=1.0;
      sfx(290,0.12,"sawtooth",0.18);
      const fx=-Math.sin(yaw),fz=-Math.cos(yaw);
      const lungeX=px+fx*0.55,lungeZ=pz+fz*0.55;
      if(canOccupy(lungeX,lungeZ)){px=lungeX;pz=lungeZ;}

      infected.forEach(inf=>{
        if(!inf.alive)return;
        const dx=inf.x-px,dz=inf.z-pz;
        const dist=Math.hypot(dx,dz);
        if(dist<=w.range){
          const dot=(dx/(dist||1))*fx+(dz/(dist||1))*fz;
          if(dot>0.2){
            // Ataque furtivo por trás em modo furtivo causa eliminação imediata
            const behindPlayer=Math.sin(yaw)*Math.sin(inf.dir)+Math.cos(yaw)*Math.cos(inf.dir)>0.35;
            if(stealth&&behindPlayer){
              applyDamage(inf,999,0.2,0.6);
              showBanner("ELIMINAÇÃO FURTIVA",750);
            }else{
              applyDamage(inf,w.dmg,0.75,0.55);
            }
          }
        }
      });
      return;
    }

    // Armas de fogo com tiro visível
    if(w.ammo<=0){reload();return;}
    lastShot=now;w.ammo--;syncWeaponUI();
    if(w.ammo===0)reload();

    sfx(weaponIdx===1?135:210,weaponIdx===1?0.18:0.11,"sawtooth",0.24);
    infected.forEach(inf=>{
      if(inf.alive&&Math.hypot(inf.x-px,inf.z-pz)<42)inf.alerted=true;
    });

    const muzzleWorld=new THREE.Vector3();
    if(weaponIdx===1)rBarrel.getWorldPosition(muzzleWorld);
    else pistolMesh.getWorldPosition(muzzleWorld);
    muzzleFlash.position.copy(muzzleWorld);
    muzzleFlash.visible=true;flashTimer=0.05;

    raycaster.setFromCamera(new THREE.Vector2(0,0),camera);
    const targets=[];infected.filter(i=>i.alive).forEach(i=>targets.push(i.mesh));
    const hits=raycaster.intersectObjects(targets,true);

    let endPoint=raycaster.ray.origin.clone().addScaledVector(raycaster.ray.direction,w.range);
    if(hits.length>0&&hits[0].distance<=w.range){
      endPoint=hits[0].point.clone();
      const hitObj=hits[0].object;
      const inf=infected.find(i=>i.alive&&(i.mesh===hitObj||hitObj.parent===i.mesh));
      if(inf)applyDamage(inf,w.dmg,weaponIdx===1?0.85:0.45,weaponIdx===1?0.6:0.3);
    }
    spawnShotTracer(muzzleWorld,endPoint,weaponIdx===1?0xffb703:0xfff3b0);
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
  document.addEventListener("wheel",function(e){
    if(!playing)return;
    selectWeapon((weaponIdx+(e.deltaY>0?1:2))%3);
  });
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
    if(e.button===0)fireOrMelee();
    if(e.button===2)aiming=true;
  });
  document.addEventListener("mouseup",function(e){if(e.button===2)aiming=false;});
  document.addEventListener("keydown",function(e){
    const k=e.key.toLowerCase();keys[k]=true;
    if(["arrowleft","arrowright","arrowup","arrowdown"," "].includes(k))e.preventDefault();
    if(k==="f")lockScreenAndPointer();
    if(k==="1")selectWeapon(0);
    if(k==="2")selectWeapon(1);
    if(k==="3")selectWeapon(2);
    if(k==="c"||k==="control")stealth=true;
    if(k==="x")aiming=true;
    if(k==="q"){listenMode=!listenMode;listenTag.style.display=listenMode?"block":"none";}
    if(k==="r")reload();
    if(k===" "&&playing)fireOrMelee();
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

    if(flashTimer>0){flashTimer-=dt;if(flashTimer<=0)muzzleFlash.visible=false;}
    for(let i=tracers.length-1;i>=0;i--){
      const t=tracers[i];t.life-=dt;t.mat.opacity=Math.max(0,t.life/0.12);
      if(t.life<=0){scene.remove(t.line);tracers.splice(i,1);}
    }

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

      if(meleeSwing>0)meleeSwing=Math.max(0,meleeSwing-dt*5.5);

      playerGroup.position.set(px,py,pz);
      playerGroup.rotation.y=yaw;
      playerGroup.scale.y=stealth?0.76:1.0;
      headPivot.rotation.x=-pitch*0.45;
      legL.rotation.x=Math.sin(walkPhase)*0.55;
      legR.rotation.x=-Math.sin(walkPhase)*0.55;
      armL.rotation.x=-0.18-Math.sin(walkPhase)*0.25;
      armR.rotation.x=meleeSwing>0?(-1.55+meleeSwing*1.1):(aiming?-1.1:(weaponIdx===2?-0.65:-0.45+Math.sin(walkPhase)*0.2));

      modeLabel.textContent=meleeSwing>0?"CORPO A CORPO":(aiming?"MIRANDO":(stealth?"FURTIVO":"MOVENDO"));
      camera.fov+=((aiming?46:64)-camera.fov)*Math.min(1,dt*12);
      camera.updateProjectionMatrix();

      const camDist=aiming?2.6:4.8;
      const sideOffset=aiming?0.95:0.55;
      const targetCamX=px - fx*camDist + rx*sideOffset;
      const targetCamY=py + (stealth?1.54:2.22) + Math.sin(pitch)*1.4;
      const targetCamZ=pz - fz*camDist + rz*sideOffset;
      camera.position.lerp(new THREE.Vector3(targetCamX,targetCamY,targetCamZ),Math.min(1,dt*14));
      camera.lookAt(px + fx*8 + rx*sideOffset, py + 1.52 - Math.sin(pitch)*2.2, pz + fz*8 + rz*sideOffset);

      scene.background.setHex(listenMode?0x111f1b:0x273530);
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

        if(inf.stunT>0){
          inf.stunT-=dt;
          inf.mesh.position.set(inf.x,0,inf.z);
          return;
        }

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
        inf.armL.rotation.x=-0.65+Math.sin(inf.phase)*0.35;
        inf.armR.rotation.x=-0.65-Math.sin(inf.phase)*0.35;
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
