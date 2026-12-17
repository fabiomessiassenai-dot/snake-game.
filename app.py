import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="TLOU2 Cidade 3D | Projéteis 3D Reais", page_icon="🌿", layout="wide")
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
#topBar{position:absolute;top:14px;left:50%;transform:translateX(-50%);background:rgba(13,19,17,.84);border:1px solid rgba(163,177,138,.28);padding:8px 22px;border-radius:6px;font-size:15px;display:flex;gap:16px;white-space:nowrap}
#listenTag{position:absolute;top:56px;left:50%;transform:translateX(-50%);background:rgba(217,119,6,.92);color:#090d16;padding:4px 14px;border-radius:999px;font-size:12px;display:none}
#promptTag{position:absolute;top:62%;left:50%;transform:translate(-50%,-50%);background:rgba(13,19,17,.9);border:1px solid rgba(233,237,201,.55);color:#fef08a;padding:7px 16px;border-radius:6px;font-size:13px;display:none}
#fsBtn{position:fixed;top:14px;right:18px;pointer-events:auto;background:rgba(15,23,42,.86);color:#f8fafc;border:1px solid rgba(255,255,255,.22);padding:8px 14px;border-radius:6px;font-size:12px;cursor:pointer;z-index:16}
#fsBtn:hover{border-color:#a3b18a;color:#dad7cd}
#botLeft{position:absolute;bottom:16px;left:20px;background:rgba(13,19,17,.84);border-left:4px solid #4ade80;padding:10px 16px;border-radius:4px;font-size:18px;line-height:1.35}
#botRight{position:absolute;bottom:16px;right:20px;background:rgba(13,19,17,.84);border-right:4px solid #e09f3e;padding:10px 16px;border-radius:4px;font-size:18px;text-align:right;line-height:1.35}
#controlsTip{position:absolute;bottom:16px;left:50%;transform:translateX(-50%);background:rgba(13,19,17,.84);border:1px solid rgba(255,255,255,.14);padding:7px 16px;border-radius:6px;font-size:12px;color:#cbd5e1;white-space:nowrap}
#reticle{position:fixed;top:50%;left:50%;transform:translate(-50%,-50%);width:14px;height:14px;border:1.5px solid rgba(248,250,252,.88);border-radius:50%;pointer-events:none;z-index:10;display:none}
#dmgTint{position:fixed;inset:0;background:radial-gradient(circle,transparent 42%,rgba(153,27,27,.62) 100%);pointer-events:none;opacity:0;z-index:9;transition:opacity 0.12s}
#banner{position:fixed;top:36%;left:50%;transform:translate(-50%,-50%);background:rgba(11,15,14,.92);border:1px solid rgba(163,177,138,.55);color:#e9edc9;padding:14px 32px;border-radius:8px;font-size:24px;font-weight:900;pointer-events:none;z-index:15;display:none;text-align:center}
#craftModal{position:fixed;inset:0;background:rgba(8,12,11,.78);z-index:25;display:none;align-items:center;justify-content:center;padding:16px}
#craftBox{background:#121a17;border:1px solid rgba(163,177,138,.5);border-radius:10px;padding:22px;width:100%;max-width:540px;color:#f1f5f9;display:flex;flex-direction:column;gap:12px}
#craftBox h2{font-size:20px;color:#e9edc9}
#craftBox p{font-size:13px;color:#a3b18a;line-height:1.45}
#craftInput{width:100%;padding:11px 13px;border-radius:6px;border:1px solid rgba(255,255,255,.22);background:#0b110f;color:#fff;font-size:14px;outline:none}
#craftInput:focus{border-color:#a3b18a}
.craftRow{display:flex;gap:10px;justify-content:flex-end}
#craftGo{background:#a3b18a;color:#0c1110;border:none;padding:10px 18px;border-radius:6px;font-weight:900;cursor:pointer}
#craftCancel{background:#27322d;color:#e2e8f0;border:1px solid rgba(255,255,255,.16);padding:10px 16px;border-radius:6px;font-weight:bold;cursor:pointer}
#overlay{position:fixed;inset:0;background:rgba(11,15,14,.9);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:14px;color:#f8fafc;z-index:20;text-align:center;padding:18px}
#overlay h1{font-size:34px;color:#dad7cd;letter-spacing:1.5px}
#overlay p{color:#a3b18a;font-size:14px;line-height:1.65;max-width:920px}
#btn{background:#a3b18a;color:#0c1110;border:none;padding:13px 40px;font-size:18px;font-weight:900;border-radius:6px;cursor:pointer}
#btn:hover{background:#ccd5ae}
</style>
</head>
<body>
<div id="gameRoot">
<div id="err"></div>
<div id="dmgTint"></div>
<div id="banner"></div>
<div id="promptTag"></div>
<button id="fsBtn" type="button">TELA CHEIA [F]</button>

<div id="craftModal">
  <div id="craftBox">
    <h2>IA CONSTRUTORA DE ARMAS</h2>
    <p>Peça o que você quiser — ex.: <i>"arma de gato"</i>, <i>"metralhadora de elefantes"</i>, <i>"canhão de pizzas"</i>, <i>"lança-tubarões"</i>, <i>"arma de coração"</i> ou qualquer outra coisa. A arma atira o que você pediu.</p>
    <input id="craftInput" type="text" placeholder="Ex.: arma de gato..." maxlength="90" />
    <div class="craftRow">
      <button id="craftCancel" type="button">FECHAR [ESC]</button>
      <button id="craftGo" type="button">CONSTRUIR ARMA</button>
    </div>
  </div>
</div>

<div id="overlay">
  <h1>TLOU2 — SEATTLE 3D + IA DE ARMAS</h1>
  <p>Aperte <b>[B]</b> e peça qualquer arma — o projétil 3D sai exatamente com o tema do que você pediu.<br>
  <b>WASD</b>: Mover &nbsp;|&nbsp; <b>Mouse / Setas ← →</b>: Câmera &nbsp;|&nbsp; <b>1–9 / Scroll</b>: Trocar Arma &nbsp;|&nbsp; <b>B</b>: IA de Armas &nbsp;|&nbsp; <b>E</b>: Coletar &nbsp;|&nbsp; <b>H</b>: Curar &nbsp;|&nbsp; <b>L</b>: Lanterna &nbsp;|&nbsp; <b>C</b>: Furtivo &nbsp;|&nbsp; <b>Q</b>: Escuta</p>
  <button id="btn" type="button">ENTRAR NA CIDADE</button>
</div>
<div id="reticle"></div>
<div id="hud">
  <div id="topBar">
    <span>INFECTADOS: <span id="remCount">0</span></span>
    <span>|</span>
    <span>KITS: <span id="medCount">1</span> [H]</span>
    <span>|</span>
    <span>ALIADO: <span id="allyStatus">EM PATRULHA</span></span>
    <span>|</span>
    <span>MODO: <span id="modeLabel">EXPLORAR</span></span>
  </div>
  <div id="listenTag">MODO ESCUTA ATIVO</div>
  <div id="botLeft">✚ <span id="hpVal">100</span></div>
  <div id="controlsTip"><b>WASD</b>: Mover &nbsp;|&nbsp; <b>1–9</b>: Armas &nbsp;|&nbsp; <b>B</b>: IA de Armas &nbsp;|&nbsp; <b>E</b>: Coletar &nbsp;|&nbsp; <b>H</b>: Curar &nbsp;|&nbsp; <b>L</b>: Lanterna &nbsp;|&nbsp; <b>C</b>: Furtivo &nbsp;|&nbsp; <b>Q</b>: Escuta</div>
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
  const remCount=document.getElementById("remCount"),medCount=document.getElementById("medCount"),allyStatus=document.getElementById("allyStatus"),modeLabel=document.getElementById("modeLabel");
  const listenTag=document.getElementById("listenTag"),promptTag=document.getElementById("promptTag");
  const hpVal=document.getElementById("hpVal"),ammoVal=document.getElementById("ammoVal"),resVal=document.getElementById("resVal"),weapName=document.getElementById("weapName");
  const banner=document.getElementById("banner"),dmgTint=document.getElementById("dmgTint");
  const craftModal=document.getElementById("craftModal"),craftInput=document.getElementById("craftInput"),craftGo=document.getElementById("craftGo"),craftCancel=document.getElementById("craftCancel");

  function getViewportSize(){return {vw:root.clientWidth||window.innerWidth||960,vh:root.clientHeight||window.innerHeight||640};}
  function resizeViewport(){const {vw,vh}=getViewportSize();camera.aspect=vw/vh;camera.updateProjectionMatrix();renderer.setSize(vw,vh);}
  function lockScreenAndPointer(){
    try{if(!document.fullscreenElement&&root.requestFullscreen){const r=root.requestFullscreen();if(r&&r.catch)r.catch(()=>{});}}catch(e){}
    try{if(renderer.domElement.requestPointerLock){const p=renderer.domElement.requestPointerLock();if(p&&p.catch)p.catch(()=>{});}}catch(e){}
  }

  function makeAsphaltTex(){
    const c=document.createElement("canvas");c.width=256;c.height=256;const x=c.getContext("2d");
    x.fillStyle="#242c27";x.fillRect(0,0,256,256);
    for(let i=0;i<3600;i++){
      const r=Math.random();
      x.fillStyle=r<0.36?"rgba(68,98,52,0.32)":(r<0.7?"rgba(48,58,50,0.32)":"rgba(14,17,15,0.3)");
      x.fillRect(Math.random()*256,Math.random()*256,2+Math.random()*4,2+Math.random()*4);
    }
    x.strokeStyle="rgba(226,232,192,0.15)";x.lineWidth=3;
    x.setLineDash([20,16]);x.beginPath();x.moveTo(128,0);x.lineTo(128,256);x.stroke();x.setLineDash([]);
    const t=new THREE.CanvasTexture(c);t.wrapS=t.wrapT=THREE.RepeatWrapping;t.repeat.set(36,36);return t;
  }

  function makeConcreteTex(){
    const c=document.createElement("canvas");c.width=256;c.height=256;const x=c.getContext("2d");
    x.fillStyle="#5a6059";x.fillRect(0,0,256,256);
    x.strokeStyle="rgba(24,28,24,0.42)";x.lineWidth=2;
    for(let i=0;i<=256;i+=64){
      x.beginPath();x.moveTo(i,0);x.lineTo(i,256);x.stroke();
      x.beginPath();x.moveTo(0,i);x.lineTo(256,i);x.stroke();
    }
    for(let i=0;i<1100;i++){
      x.fillStyle=Math.random()<0.52?"rgba(74,104,54,0.28)":"rgba(32,36,32,0.22)";
      x.fillRect(Math.random()*256,Math.random()*256,3+Math.random()*5,3+Math.random()*5);
    }
    const t=new THREE.CanvasTexture(c);t.wrapS=t.wrapT=THREE.RepeatWrapping;t.repeat.set(4,4);return t;
  }

  function makeDirtTex(){
    const c=document.createElement("canvas");c.width=256;c.height=256;const x=c.getContext("2d");
    x.fillStyle="#473728";x.fillRect(0,0,256,256);
    for(let i=0;i<2400;i++){
      const r=Math.random();
      x.fillStyle=r<0.45?"rgba(58,86,40,0.35)":(r<0.78?"rgba(88,68,48,0.35)":"rgba(34,25,18,0.35)");
      x.fillRect(Math.random()*256,Math.random()*256,2+Math.random()*5,2+Math.random()*5);
    }
    const t=new THREE.CanvasTexture(c);t.wrapS=t.wrapT=THREE.RepeatWrapping;t.repeat.set(2,2);return t;
  }

  function makeFacadeTex(baseHex,isStore){
    const c=document.createElement("canvas");c.width=256;c.height=256;const x=c.getContext("2d");
    x.fillStyle=baseHex;x.fillRect(0,0,256,256);
    x.strokeStyle="rgba(18,22,18,0.36)";x.lineWidth=2;
    if(!isStore){
      for(let y=0;y<256;y+=16){x.beginPath();x.moveTo(0,y);x.lineTo(256,y);x.stroke();}
    }else{
      for(let xx=0;xx<=256;xx+=64){x.beginPath();x.moveTo(xx,0);x.lineTo(xx,256);x.stroke();}
    }
    const grad=x.createLinearGradient(0,256,0,50);
    grad.addColorStop(0,"rgba(52,86,40,0.82)");grad.addColorStop(0.55,"rgba(68,98,52,0.32)");grad.addColorStop(1,"rgba(52,86,40,0)");
    x.fillStyle=grad;x.fillRect(0,0,256,256);
    for(let i=0;i<360;i++){
      x.fillStyle=Math.random()<0.6?"rgba(64,96,48,0.26)":"rgba(26,30,24,0.22)";
      x.fillRect(Math.random()*256,80+Math.random()*176,4+Math.random()*8,3+Math.random()*6);
    }
    return new THREE.CanvasTexture(c);
  }

  function makeSignTex(text,bgHex,fgHex){
    const c=document.createElement("canvas");c.width=512;c.height=128;const x=c.getContext("2d");
    x.fillStyle=bgHex;x.fillRect(0,0,512,128);
    x.strokeStyle="rgba(0,0,0,0.45)";x.lineWidth=8;x.strokeRect(4,4,504,120);
    x.fillStyle=fgHex;x.font="bold 50px Arial";x.textAlign="center";x.textBaseline="middle";
    x.fillText(text,256,66);
    return new THREE.CanvasTexture(c);
  }

  const CITY_HALF=88;
  const scene=new THREE.Scene();
  scene.background=new THREE.Color(0x25332e);
  scene.fog=new THREE.FogExp2(0x283731,0.0095);

  const {vw,vh}=getViewportSize();
  const camera=new THREE.PerspectiveCamera(64,vw/vh,0.1,220);
  const renderer=new THREE.WebGLRenderer({antialias:true});
  renderer.setSize(vw,vh);
  renderer.shadowMap.enabled=true;renderer.shadowMap.type=THREE.PCFSoftShadowMap;
  renderer.toneMapping=THREE.ACESFilmicToneMapping;renderer.toneMappingExposure=1.06;
  root.appendChild(renderer.domElement);

  scene.add(new THREE.HemisphereLight(0xb7c9b0,0x241d15,0.96));
  const sun=new THREE.DirectionalLight(0xe6edd8,1.22);
  sun.position.set(40,56,32);sun.castShadow=true;
  sun.shadow.mapSize.width=1024;sun.shadow.mapSize.height=1024;
  sun.shadow.camera.left=-80;sun.shadow.camera.right=80;
  sun.shadow.camera.top=80;sun.shadow.camera.bottom=-80;
  scene.add(sun);

  const asphaltTex=makeAsphaltTex();
  const ground=new THREE.Mesh(
    new THREE.PlaneGeometry(CITY_HALF*2,CITY_HALF*2),
    new THREE.MeshStandardMaterial({map:asphaltTex,bumpMap:asphaltTex,bumpScale:0.06,roughness:0.9})
  );
  ground.rotation.x=-Math.PI/2;ground.receiveShadow=true;scene.add(ground);

  const concreteMat=new THREE.MeshStandardMaterial({map:makeConcreteTex(),bumpMap:makeConcreteTex(),bumpScale:0.04,roughness:0.88});
  const dirtMat=new THREE.MeshStandardMaterial({map:makeDirtTex(),bumpMap:makeDirtTex(),bumpScale:0.08,roughness:0.95});
  const barkMat=new THREE.MeshStandardMaterial({color:0x3e2f23,roughness:0.95});
  const roofMat=new THREE.MeshStandardMaterial({color:0x343f39,roughness:0.88});
  const trimMat=new THREE.MeshStandardMaterial({color:0x4b4237,roughness:0.86});
  const winMat=new THREE.MeshStandardMaterial({color:0x10171a,roughness:0.2,metalness:0.5});
  const mossBushMat=new THREE.MeshStandardMaterial({color:0x3b6332,roughness:0.9});
  const vineMat=new THREE.MeshStandardMaterial({color:0x4b773c,roughness:0.85});
  const poleMat=new THREE.MeshStandardMaterial({color:0x2a3135,metalness:0.65,roughness:0.45});
  const carRustMat=new THREE.MeshStandardMaterial({color:0x4f3d34,roughness:0.84,metalness:0.25});
  const carMossMat=new THREE.MeshStandardMaterial({color:0x3c5e32,roughness:0.9});
  const stripeMat=new THREE.MeshBasicMaterial({color:0xd6d3c4,transparent:true,opacity:0.45});

  const colliders=[],walkSurfaces=[],pickups=[],stealthZones=[];

  function addCollider(x,z,bw,bd,minY=0,maxY=99){colliders.push({minX:x-bw/2,maxX:x+bw/2,minZ:z-bd/2,maxZ:z+bd/2,minY,maxY});}
  function addWalkSurface(x,z,bw,bd,topY){walkSurfaces.push({minX:x-bw/2,maxX:x+bw/2,minZ:z-bd/2,maxZ:z+bd/2,topY});}
  function addWallSeg(x,y,z,bw,bh,bd,mat,collide=true){
    const m=new THREE.Mesh(new THREE.BoxGeometry(bw,bh,bd),mat);
    m.position.set(x,y,z);m.castShadow=true;m.receiveShadow=true;scene.add(m);
    if(collide)addCollider(x,z,bw,bd,y-bh/2,y+bh/2);return m;
  }
  function addCrosswalk(cx,cz,horizontal=true){
    for(let i=-3;i<=3;i++){
      const w=horizontal?0.6:3.2,d=horizontal?3.2:0.6;
      const stripe=new THREE.Mesh(new THREE.PlaneGeometry(w,d),stripeMat);
      stripe.rotation.x=-Math.PI/2;stripe.position.set(horizontal?cx+i*1.1:cx,0.03,horizontal?cz:cz+i*1.1);scene.add(stripe);
    }
  }
  addCrosswalk(0,-6.5,true);addCrosswalk(0,6.5,true);addCrosswalk(-6.5,0,false);addCrosswalk(6.5,0,false);

  function addSidewalkBlock(x,z,w,d){
    const slab=new THREE.Mesh(new THREE.BoxGeometry(w,0.14,d),concreteMat);slab.position.set(x,0.07,z);slab.receiveShadow=true;scene.add(slab);
    const dirtPatch=new THREE.Mesh(new THREE.BoxGeometry(w*0.84,0.04,d*0.84),dirtMat);dirtPatch.position.set(x,0.15,z);dirtPatch.receiveShadow=true;scene.add(dirtPatch);
  }

  const grassCount=1400,grassBladeGeo=new THREE.ConeGeometry(0.065,0.44,4);
  grassBladeGeo.translate(0,0.22,0);
  const grassBladeMat=new THREE.MeshStandardMaterial({color:0x477336,roughness:0.86});
  const grassInst=new THREE.InstancedMesh(grassBladeGeo,grassBladeMat,grassCount);grassInst.receiveShadow=true;
  const dummy=new THREE.Object3D();
  for(let i=0;i<grassCount;i++){
    const gx=(Math.random()-0.5)*(CITY_HALF*1.86),gz=(Math.random()-0.5)*(CITY_HALF*1.86);
    dummy.position.set(gx,0.12,gz);dummy.rotation.set((Math.random()-0.5)*0.35,Math.random()*Math.PI*2,(Math.random()-0.5)*0.35);
    const sc=0.7+Math.random()*1.15;dummy.scale.set(sc,sc*(0.7+Math.random()*0.7),sc);dummy.updateMatrix();grassInst.setMatrixAt(i,dummy.matrix);
  }
  grassInst.instanceMatrix.needsUpdate=true;scene.add(grassInst);

  function addTallGrassPatch(x,z,radius=2.4){
    stealthZones.push({x,z,r:radius});
    for(let i=0;i<26;i++){
      const ang=Math.random()*Math.PI*2,dist=Math.random()*radius;
      const bush=new THREE.Mesh(new THREE.ConeGeometry(0.28+Math.random()*0.25,0.72+Math.random()*0.38,5),mossBushMat);
      bush.position.set(x+Math.cos(ang)*dist,0.42,z+Math.sin(ang)*dist);bush.castShadow=true;scene.add(bush);
    }
  }

  function addBranchedTree(x,z,scale=1){
    const tree=new THREE.Group(),trunkH=3.4*scale;
    const trunk=new THREE.Mesh(new THREE.CylinderGeometry(0.24*scale,0.46*scale,trunkH,8),barkMat);trunk.position.y=trunkH/2;trunk.castShadow=true;tree.add(trunk);
    const branchSpecs=[
      [0,trunkH*0.72,0,0.55,1.8*scale,0.13*scale],[0,trunkH*0.82,0,-0.52,1.9*scale,0.13*scale],
      [0,trunkH*0.78,0.48,0,1.75*scale,0.12*scale],[0,trunkH*0.86,-0.46,0,1.7*scale,0.12*scale]
    ];
    branchSpecs.forEach(([bx,by,rz,rx,bLen,bRad])=>{
      const br=new THREE.Mesh(new THREE.CylinderGeometry(bRad*0.6,bRad,bLen,6),barkMat);
      br.position.set(bx+Math.sin(-rz)*bLen*0.35,by+bLen*0.32,Math.sin(rx)*bLen*0.35);br.rotation.set(rx,0,rz);br.castShadow=true;tree.add(br);
      const tipX=br.position.x+Math.sin(-rz)*bLen*0.42,tipY=br.position.y+bLen*0.36,tipZ=br.position.z+Math.sin(rx)*bLen*0.42;
      const foliage=new THREE.Mesh(new THREE.DodecahedronGeometry(1.45*scale,1),Math.random()<0.5?mossBushMat:vineMat);
      foliage.position.set(tipX,tipY+0.45*scale,tipZ);foliage.castShadow=true;tree.add(foliage);
    });
    const topCrown=new THREE.Mesh(new THREE.DodecahedronGeometry(1.85*scale,1),vineMat);topCrown.position.set(0,trunkH+1.15*scale,0);topCrown.castShadow=true;tree.add(topCrown);
    tree.position.set(x,0,z);scene.add(tree);addCollider(x,z,0.95*scale,0.95*scale,0,5);
  }

  function addPickupItem(x,y,z,type){
    const isMed=type==="med";
    const box=new THREE.Mesh(new THREE.BoxGeometry(0.45,0.28,0.35),new THREE.MeshStandardMaterial({color:isMed?0xe2e8f0:0xd97706,emissive:isMed?0x16a34a:0xb45309,emissiveIntensity:0.45,roughness:0.5}));
    box.position.set(x,y+0.14,z);box.castShadow=true;scene.add(box);pickups.push({x,y,z,type,mesh:box,collected:false});
  }

  function addBuilding(opts){
    const {cx,cz,w,h,d,colorHex,floors=1,isShop=false,rotY=0,shopLabel="",signBg="#2f3e34",signFg="#e9edc9",awningColor=0x3a4f41}=opts;
    const wMat=new THREE.MeshStandardMaterial({map:makeFacadeTex(colorHex,isShop),bumpMap:makeFacadeTex(colorHex,isShop),bumpScale:0.05,roughness:0.88});
    const t=0.45,doorGap=3.4,sideW=(w-doorGap)/2,cos=Math.cos(rotY),sin=Math.sin(rotY);
    function toWorld(lx,lz){return {wx:cx+lx*cos+lz*sin,wz:cz-lx*sin+lz*cos};}
    function placeWall(lx,ly,lz,bw,bh,bd,collide=true,mat=wMat,walkTop=false){
      const {wx,wz}=toWorld(lx,lz),effW=Math.abs(bw*cos)+Math.abs(bd*sin),effD=Math.abs(bw*sin)+Math.abs(bd*cos);
      const m=new THREE.Mesh(new THREE.BoxGeometry(bw,bh,bd),mat);m.position.set(wx,ly,wz);m.rotation.y=rotY;m.castShadow=true;m.receiveShadow=true;scene.add(m);
      if(collide)addCollider(wx,wz,effW,effD,ly-bh/2,ly+bh/2);
      if(walkTop)addWalkSurface(wx,wz,effW,effD,ly+bh/2);
    }
    placeWall(0,h/2,-d/2,w,h,t,true);placeWall(-w/2,h/2,0,t,h,d,true);placeWall(w/2,h/2,0,t,h,d,true);
    placeWall(-doorGap/2-sideW/2,h/2,d/2,sideW,h,t,true);placeWall(doorGap/2+sideW/2,h/2,d/2,sideW,h,t,true);
    placeWall(0,h-0.55-(floors>1?1.8:0),d/2,doorGap,1.1+(floors>1?3.6:0),t,false);
    placeWall(-w/2-0.03,2.2,-d*0.15,0.12,1.2,1.3,false,winMat);placeWall(w/2+0.03,2.2,d*0.12,0.12,1.2,1.3,false,winMat);

    if(floors===2){
      const floor2Y=3.8;
      placeWall(-w*0.26,5.4,d/2+0.04,1.5,1.4,0.12,false,winMat);placeWall(w*0.26,5.4,d/2+0.04,1.5,1.4,0.12,false,winMat);
      placeWall(-w/2-0.03,5.4,0,0.12,1.4,1.6,false,winMat);placeWall(w/2+0.03,5.4,0,0.12,1.4,1.6,false,winMat);
      placeWall(0,4.05,d/2+0.85,w*0.62,0.18,1.5,false,trimMat);placeWall(0,4.55,d/2+1.52,w*0.62,0.85,0.12,false,poleMat);
      placeWall(-w*0.18,floor2Y-0.11,-d*0.12,w*0.56,0.22,d*0.68,false,trimMat,true);
      const steps=10,stepRise=floor2Y/steps,stepDepth=0.42,startZ=-d*0.36,stairX=w*0.24;
      for(let s=0;s<steps;s++){
        const curTop=(s+1)*stepRise,stepZ=startZ+s*stepDepth;
        placeWall(stairX,curTop/2,stepZ,1.45,curTop,stepDepth,false,trimMat,true);
      }
      const pTop=toWorld(-w*0.22,-d*0.15);addPickupItem(pTop.wx,floor2Y,pTop.wz,Math.random()<0.5?"med":"ammo");
    }

    const roof=new THREE.Mesh(new THREE.ConeGeometry(Math.max(w,d)*0.76,1.9,4),roofMat);
    roof.rotation.y=Math.PI/4+rotY;roof.position.set(cx,h+0.95,cz);roof.castShadow=true;scene.add(roof);

    if(isShop){
      const signMat=new THREE.MeshStandardMaterial({map:makeSignTex(shopLabel,signBg,signFg),roughness:0.75});
      const awningMat=new THREE.MeshStandardMaterial({color:awningColor,roughness:0.86});
      placeWall(0,h-0.55,d/2+0.26,w*0.78,0.78,0.2,false,signMat);placeWall(0,2.8,d/2+0.8,w*0.86,0.15,1.4,false,awningMat);
      placeWall(-1.8,0.55,-d*0.2,3.4,1.1,0.95,true,trimMat);placeWall(2.1,0.85,-d*0.25,1.2,1.7,1.0,true,trimMat);
      const pShop=toWorld(0,-d*0.1);addPickupItem(pShop.wx,0,pShop.wz,shopLabel.includes("FARMÁCIA")?"med":"ammo");
    }else{
      placeWall(1.7,0.45,-d*0.2,2.4,0.9,1.0,true,trimMat);placeWall(-2.0,0.45,d*0.15,1.5,0.9,0.9,true,trimMat);
    }
    const ivy=new THREE.Mesh(new THREE.DodecahedronGeometry(1.4,1),vineMat);
    ivy.position.set(cx+(-w/2+0.5)*cos+(d/2+0.4)*sin,1.05,cz-(-w/2+0.5)*sin+(d/2+0.4)*cos);ivy.castShadow=true;scene.add(ivy);
  }

  function addAbandonedCar(x,z,rotY=0){
    const car=new THREE.Group();
    const body=new THREE.Mesh(new THREE.BoxGeometry(2.05,0.78,4.2),carRustMat);body.position.y=0.68;body.castShadow=true;car.add(body);
    const cabin=new THREE.Mesh(new THREE.BoxGeometry(1.75,0.62,2.0),winMat);cabin.position.set(0,1.34,-0.2);cabin.castShadow=true;car.add(cabin);
    const mossPatch=new THREE.Mesh(new THREE.DodecahedronGeometry(0.9,1),carMossMat);mossPatch.position.set(-0.4,1.55,-0.1);car.add(mossPatch);
    [[-1.02,0.34,1.35],[1.02,0.34,1.35],[-1.02,0.34,-1.35],[1.02,0.34,-1.35]].forEach(([wx,wy,wz])=>{
      const wh=new THREE.Mesh(new THREE.CylinderGeometry(0.34,0.34,0.22,10),poleMat);wh.rotation.z=Math.PI/2;wh.position.set(wx,wy,wz);car.add(wh);
    });
    car.position.set(x,0,z);car.rotation.y=rotY;scene.add(car);
    const cos=Math.abs(Math.cos(rotY)),sin=Math.abs(Math.sin(rotY));addCollider(x,z,2.1*cos+4.2*sin,2.1*sin+4.2*cos,0,2.2);
  }
  function addStreetLamp(x,z,rotY=0){
    const g=new THREE.Group(),post=new THREE.Mesh(new THREE.CylinderGeometry(0.1,0.14,5.0,8),poleMat);post.position.y=2.5;post.castShadow=true;g.add(post);
    const arm=new THREE.Mesh(new THREE.BoxGeometry(1.15,0.1,0.1),poleMat);arm.position.set(0.48,4.95,0);g.add(arm);
    const bulb=new THREE.Mesh(new THREE.BoxGeometry(0.36,0.12,0.22),new THREE.MeshStandardMaterial({color:0xfde68a,emissive:0xd97706,emissiveIntensity:0.4}));bulb.position.set(0.92,4.88,0);g.add(bulb);
    g.position.set(x,0,z);g.rotation.y=rotY;scene.add(g);addCollider(x,z,0.45,0.45,0,5);
  }
  function addTrafficLight(x,z,rotY=0){
    const g=new THREE.Group(),post=new THREE.Mesh(new THREE.CylinderGeometry(0.09,0.11,4.6,8),poleMat);post.position.y=2.3;g.add(post);
    const box=new THREE.Mesh(new THREE.BoxGeometry(0.36,0.9,0.32),poleMat);box.position.set(0,4.2,0.1);g.add(box);
    [0xef4444,0xf59e0b,0x22c55e].forEach((col,i)=>{
      const l=new THREE.Mesh(new THREE.SphereGeometry(0.09,8,8),new THREE.MeshBasicMaterial({color:col}));l.position.set(0,4.45-i*0.25,0.26);g.add(l);
    });
    g.position.set(x,0,z);g.rotation.y=rotY;scene.add(g);addCollider(x,z,0.45,0.45,0,4.8);
  }
  function addBench(x,z,rotY=0){
    const g=new THREE.Group(),seat=new THREE.Mesh(new THREE.BoxGeometry(1.8,0.12,0.55),trimMat);seat.position.y=0.48;g.add(seat);
    const back=new THREE.Mesh(new THREE.BoxGeometry(1.8,0.48,0.1),trimMat);back.position.set(0,0.75,-0.22);g.add(back);
    g.position.set(x,0,z);g.rotation.y=rotY;scene.add(g);addCollider(x,z,1.8,0.65,0,1.2);
  }
  function addDumpster(x,z,rotY=0){
    const m=new THREE.Mesh(new THREE.BoxGeometry(2.1,1.3,1.25),new THREE.MeshStandardMaterial({color:0x2d4a36,roughness:0.86}));
    m.position.set(x,0.65,z);m.rotation.y=rotY;m.castShadow=true;scene.add(m);addCollider(x,z,2.1,1.3,0,1.4);
  }
  function addHydrant(x,z){
    const h=new THREE.Mesh(new THREE.CylinderGeometry(0.14,0.17,0.72,8),new THREE.MeshStandardMaterial({color:0x991b1b,roughness:0.75}));
    h.position.set(x,0.36,z);h.castShadow=true;scene.add(h);addCollider(x,z,0.4,0.4,0,0.9);
  }

  addWallSeg(0,3,-CITY_HALF,CITY_HALF*2,6,2,mossBushMat,true);addWallSeg(0,3,CITY_HALF,CITY_HALF*2,6,2,mossBushMat,true);
  addWallSeg(-CITY_HALF,3,0,2,6,CITY_HALF*2,mossBushMat,true);addWallSeg(CITY_HALF,3,0,2,6,CITY_HALF*2,mossBushMat,true);

  [[-18,-18],[18,-18],[-18,18],[18,18],[-54,-18],[54,-18],[-54,18],[54,18],[-18,-54],[18,-54],[-18,54],[18,54]].forEach(b=>addSidewalkBlock(b[0],b[1],22,22));

  addBuilding({cx:-18,cz:-20,w:10.5,h:7.4,d:9.5,colorHex:"#7f6a52",floors:2,isShop:false,rotY:0});
  addBuilding({cx:18,cz:-20,w:11.5,h:4.6,d:9.5,colorHex:"#6d5d4b",floors:1,isShop:true,rotY:0,shopLabel:"FARMÁCIA",signBg:"#1e3a2f",signFg:"#d8f3dc",awningColor:0x2d6a4f});
  addBuilding({cx:-18,cz:20,w:11.0,h:4.6,d:9.5,colorHex:"#7a654e",floors:1,isShop:true,rotY:Math.PI,shopLabel:"CAFÉ SEATTLE",signBg:"#3b2f2f",signFg:"#fde68a",awningColor:0x7f4f24});
  addBuilding({cx:18,cz:20,w:10.5,h:7.4,d:9.5,colorHex:"#655849",floors:2,isShop:false,rotY:Math.PI});
  addBuilding({cx:-54,cz:-20,w:11.5,h:4.6,d:9.5,colorHex:"#74614c",floors:1,isShop:true,rotY:0,shopLabel:"LIVRARIA",signBg:"#2b2d42",signFg:"#edf2f4",awningColor:0x3d405b});
  addBuilding({cx:54,cz:-20,w:10.5,h:7.4,d:9.5,colorHex:"#7c6750",floors:2,isShop:false,rotY:0});
  addBuilding({cx:-54,cz:20,w:10.5,h:7.4,d:9.5,colorHex:"#6c5c49",floors:2,isShop:false,rotY:Math.PI});
  addBuilding({cx:54,cz:20,w:11.5,h:4.6,d:9.5,colorHex:"#7b6651",floors:1,isShop:true,rotY:Math.PI,shopLabel:"MERCADO",signBg:"#4a2511",signFg:"#f4a261",awningColor:0x9c6644});
  addBuilding({cx:-18,cz:-56,w:11.0,h:7.4,d:9.5,colorHex:"#78644e",floors:2,isShop:false,rotY:0});
  addBuilding({cx:18,cz:-56,w:11.5,h:4.6,d:9.5,colorHex:"#695a49",floors:1,isShop:true,rotY:0,shopLabel:"OFICINA",signBg:"#252525",signFg:"#e9c46a",awningColor:0x4a4e69});
  addBuilding({cx:-18,cz:56,w:11.5,h:4.6,d:9.5,colorHex:"#725f4a",floors:1,isShop:true,rotY:Math.PI,shopLabel:"PADARIA",signBg:"#5c3d2e",signFg:"#f5ebe0",awningColor:0x774936});
  addBuilding({cx:18,cz:56,w:10.5,h:7.4,d:9.5,colorHex:"#7e6953",floors:2,isShop:false,rotY:Math.PI});

  addAbandonedCar(-6,-14,0.12);addAbandonedCar(6,24,-0.08);addAbandonedCar(-34,-8,Math.PI/2+0.06);addAbandonedCar(34,10,-Math.PI/2-0.05);addAbandonedCar(5,-44,0.04);
  [[-7,-24],[7,-24],[-7,24],[7,24],[-27,-7],[-27,7],[27,-7],[27,7],[-41,-26],[41,-26],[-41,26],[41,26]].forEach((p,idx)=>addStreetLamp(p[0],p[1],idx%2===0?0:Math.PI));
  addTrafficLight(-8.5,-8.5,0);addTrafficLight(8.5,8.5,Math.PI);addBench(-11,11,0);addBench(11,-11,Math.PI);
  addDumpster(-25,-12,0);addDumpster(25,12,0);addHydrant(-8.2,14);addHydrant(8.2,-14);
  addTallGrassPatch(-4.5,32,2.5);addTallGrassPatch(5.2,12,2.4);addTallGrassPatch(-5.5,-10,2.5);
  addBranchedTree(-9,-9,1.2);addBranchedTree(9,-9,1.1);addBranchedTree(-9,9,1.15);addBranchedTree(9,9,1.25);
  addBranchedTree(-26,-38,1.2);addBranchedTree(26,-38,1.1);addBranchedTree(-26,38,1.15);addBranchedTree(26,38,1.2);

  function addFaceFeatures(parent, opts){
    const {eyeY=0.15,eyeSpread=0.062,eyeZ=0.148,irisColor=0x3f6212,browColor=0x5c291b,lipColor=0xb57664,mouthY=0.055,mouthW=0.075,mouthH=0.018,openMouth=false}=opts;
    const scleraMat=new THREE.MeshBasicMaterial({color:0xf8fafc}),irisMat=new THREE.MeshBasicMaterial({color:irisColor}),browMat=new THREE.MeshBasicMaterial({color:browColor});
    const noseMat=new THREE.MeshStandardMaterial({color:opts.skinColor||0xe3bc9f,roughness:0.65}),mouthMat=new THREE.MeshBasicMaterial({color:openMouth?0x2a0909:lipColor});
    [-1,1].forEach(side=>{
      const eyeW=new THREE.Mesh(new THREE.BoxGeometry(0.038,0.026,0.016),scleraMat);eyeW.position.set(side*eyeSpread,eyeY,eyeZ);parent.add(eyeW);
      const iris=new THREE.Mesh(new THREE.BoxGeometry(0.02,0.022,0.018),irisMat);iris.position.set(side*eyeSpread,eyeY,eyeZ+0.003);parent.add(iris);
      const brow=new THREE.Mesh(new THREE.BoxGeometry(0.046,0.016,0.018),browMat);brow.position.set(side*eyeSpread,eyeY+0.025,eyeZ);brow.rotation.z=side*(opts.browTilt||0.08);parent.add(brow);
    });
    const nose=new THREE.Mesh(new THREE.BoxGeometry(0.026,0.042,0.034),noseMat);nose.position.set(0,eyeY-0.045,eyeZ+0.012);parent.add(nose);
    const mouth=new THREE.Mesh(new THREE.BoxGeometry(mouthW,mouthH,0.016),mouthMat);mouth.position.set(0,mouthY,eyeZ);parent.add(mouth);
  }

  function buildHumanCharacter(opts){
    const {shirtHex,skinHex,hairHex,pantsHex,irisHex,hasPack=true,hasBun=true}=opts,g=new THREE.Group();
    const shirtMat=new THREE.MeshStandardMaterial({color:shirtHex,roughness:0.84}),skinMat=new THREE.MeshStandardMaterial({color:skinHex,roughness:0.66});
    const hairMat=new THREE.MeshStandardMaterial({color:hairHex,roughness:0.85}),pantsMat=new THREE.MeshStandardMaterial({color:pantsHex,roughness:0.88});
    const bootMat=new THREE.MeshStandardMaterial({color:0x2c221c,roughness:0.9}),packMat=new THREE.MeshStandardMaterial({color:0x5e4a38,roughness:0.9});
    const pelvis=new THREE.Mesh(new THREE.BoxGeometry(0.46,0.22,0.26),pantsMat);pelvis.position.y=0.84;pelvis.castShadow=true;g.add(pelvis);
    const chest=new THREE.Mesh(new THREE.BoxGeometry(0.5,0.62,0.28),shirtMat);chest.position.y=1.24;chest.castShadow=true;g.add(chest);
    const neck=new THREE.Mesh(new THREE.CylinderGeometry(0.085,0.095,0.14,8),skinMat);neck.position.y=1.6;g.add(neck);
    const headPivot=new THREE.Group();headPivot.position.set(0,1.68,0);
    const headOrient=new THREE.Group();headOrient.rotation.y=Math.PI;
    const headMesh=new THREE.Mesh(new THREE.SphereGeometry(0.165,14,12),skinMat);headMesh.scale.set(0.92,1.06,0.96);headMesh.position.y=0.14;headMesh.castShadow=true;headOrient.add(headMesh);
    addFaceFeatures(headOrient,{eyeY:0.155,eyeSpread:0.06,eyeZ:0.148,irisColor:irisHex,browColor:hairHex,lipColor:0xb87565,mouthY:0.055,mouthW:0.072,mouthH:0.016,skinColor:skinHex});
    const hairCap=new THREE.Mesh(new THREE.SphereGeometry(0.175,14,12),hairMat);hairCap.scale.set(0.96,1.04,1.04);hairCap.position.set(0,0.16,-0.015);headOrient.add(hairCap);
    if(hasBun){const bun=new THREE.Mesh(new THREE.SphereGeometry(0.085,8,8),hairMat);bun.position.set(0,0.14,-0.175);headOrient.add(bun);}
    headPivot.add(headOrient);g.add(headPivot);
    if(hasPack){const pack=new THREE.Mesh(new THREE.BoxGeometry(0.38,0.52,0.18),packMat);pack.position.set(0,1.28,0.22);pack.castShadow=true;g.add(pack);}
    function makeLeg(xPos){
      const pivot=new THREE.Group();pivot.position.set(xPos,0.78,0);
      const thigh=new THREE.Mesh(new THREE.BoxGeometry(0.16,0.4,0.18),pantsMat);thigh.position.y=-0.2;thigh.castShadow=true;pivot.add(thigh);
      const shin=new THREE.Mesh(new THREE.BoxGeometry(0.14,0.36,0.16),pantsMat);shin.position.y=-0.54;shin.castShadow=true;pivot.add(shin);
      const boot=new THREE.Mesh(new THREE.BoxGeometry(0.15,0.1,0.24),bootMat);boot.position.set(0,-0.73,-0.04);pivot.add(boot);
      g.add(pivot);return pivot;
    }
    const legL=makeLeg(-0.13),legR=makeLeg(0.13);
    function makeArm(xPos){
      const pivot=new THREE.Group();pivot.position.set(xPos,1.5,0);
      const sleeve=new THREE.Mesh(new THREE.BoxGeometry(0.13,0.24,0.14),shirtMat);sleeve.position.y=-0.11;sleeve.castShadow=true;pivot.add(sleeve);
      const forearm=new THREE.Mesh(new THREE.BoxGeometry(0.11,0.28,0.12),skinMat);forearm.position.y=-0.34;forearm.castShadow=true;pivot.add(forearm);
      const hand=new THREE.Group();hand.position.set(0,-0.48,-0.02);pivot.add(hand);return {pivot,hand};
    }
    const armL=makeArm(-0.31),armR=makeArm(0.31);g.add(armL.pivot,armR.pivot);
    return {group:g,headPivot,legL,legR,armL,armR};
  }

  const playerRig=buildHumanCharacter({shirtHex:0x7c8280,skinHex:0xe3bc9f,hairHex:0x6b3222,pantsHex:0x2b333a,irisHex:0x4d7c0f,hasPack:true,hasBun:true});
  const playerGroup=playerRig.group,headPivot=playerRig.headPivot,legL=playerRig.legL,legR=playerRig.legR,armL=playerRig.armL,armR=playerRig.armR;
  const gunMat=new THREE.MeshStandardMaterial({color:0x1b2026,metalness:0.7,roughness:0.32});

  const flashlight=new THREE.SpotLight(0xfff1c9,0,28,Math.PI/5,0.45,1.2);
  flashlight.position.set(0.2,1.52,-0.1);
  const flashTarget=new THREE.Object3D();flashTarget.position.set(0.2,1.1,-10);
  playerGroup.add(flashlight,flashTarget);flashlight.target=flashTarget;

  const muzzleFlash=new THREE.Mesh(new THREE.SphereGeometry(0.15,8,8),new THREE.MeshBasicMaterial({color:0xffd166,transparent:true,opacity:0.92}));
  muzzleFlash.visible=false;scene.add(muzzleFlash);scene.add(playerGroup);

  const allyRig=buildHumanCharacter({shirtHex:0x4f6d52,skinHex:0xd8ab8a,hairHex:0x3b2316,pantsHex:0x363b40,irisHex:0x2563eb,hasPack:true,hasBun:false});
  const allyGun=new THREE.Mesh(new THREE.BoxGeometry(0.05,0.065,0.24),gunMat);allyGun.position.set(0,0.02,-0.1);
  allyRig.armR.hand.add(allyGun);allyRig.armR.pivot.rotation.x=-1.2;scene.add(allyRig.group);
  const ally={x:-2.2,z:45.5,phase:0,shootCd:0.9,dir:0};

  function hashText(str){
    let h=2166136261;
    for(let i=0;i<str.length;i++){h^=str.charCodeAt(i);h=Math.imul(h,16777619);}
    return (h>>>0);
  }

  // Construtor de projéteis 3D: monta gato, elefante, pizza, tubarão, coração, ou um objeto 3D único para qualquer palavra
  function buildProjectileMesh(theme, colorHex, seed){
    const g=new THREE.Group();
    const mainM=new THREE.MeshStandardMaterial({
      color:theme==="elephant"?0x7c8288:(theme==="pizza"?0xeab308:(theme==="cat"?0xf59e0b:colorHex)),
      roughness:0.62,metalness:0.2
    });
    const detailM=new THREE.MeshStandardMaterial({
      color:theme==="elephant"?0xf8fafc:(theme==="pizza"?0xdc2626:(theme==="cat"?0x4ade80:0xffffff)),
      roughness:0.5
    });

    if(theme==="cat"){
      // Corpo, cabeça, orelhas pontudas, olhos verdes, bigodes e cauda de gato
      const body=new THREE.Mesh(new THREE.BoxGeometry(0.24,0.22,0.42),mainM);body.position.y=0.1;g.add(body);
      const head=new THREE.Mesh(new THREE.SphereGeometry(0.15,12,10),mainM);head.position.set(0,0.24,-0.22);g.add(head);
      [-0.085,0.085].forEach(ex=>{
        const ear=new THREE.Mesh(new THREE.ConeGeometry(0.065,0.14,4),mainM);
        ear.position.set(ex,0.39,-0.22);ear.rotation.z=-ex*1.8;g.add(ear);
        const eye=new THREE.Mesh(new THREE.SphereGeometry(0.025,8,8),detailM);
        eye.position.set(ex*0.65,0.26,-0.35);g.add(eye);
      });
      const tail=new THREE.Mesh(new THREE.CylinderGeometry(0.022,0.032,0.34,6),mainM);
      tail.position.set(0,0.24,0.24);tail.rotation.x=0.75;g.add(tail);
    }else if(theme==="elephant"){
      const body=new THREE.Mesh(new THREE.BoxGeometry(0.38,0.34,0.52),mainM);body.position.y=0.16;g.add(body);
      const head=new THREE.Mesh(new THREE.BoxGeometry(0.32,0.3,0.3),mainM);head.position.set(0,0.24,-0.34);g.add(head);
      const trunk=new THREE.Mesh(new THREE.BoxGeometry(0.1,0.34,0.12),mainM);trunk.position.set(0,0.08,-0.5);trunk.rotation.x=0.25;g.add(trunk);
      [-0.22,0.22].forEach(ex=>{
        const ear=new THREE.Mesh(new THREE.BoxGeometry(0.06,0.26,0.22),mainM);ear.position.set(ex,0.24,-0.32);g.add(ear);
        const tusk=new THREE.Mesh(new THREE.BoxGeometry(0.04,0.04,0.18),detailM);tusk.position.set(ex*0.55,0.12,-0.52);g.add(tusk);
      });
      g.scale.setScalar(0.85);
    }else if(theme==="pizza"){
      const slice=new THREE.Mesh(new THREE.ConeGeometry(0.34,0.06,3),mainM);slice.rotation.x=-Math.PI/2;g.add(slice);
      for(let i=0;i<3;i++){
        const pep=new THREE.Mesh(new THREE.CylinderGeometry(0.05,0.05,0.07,8),detailM);
        pep.rotation.x=Math.PI/2;pep.position.set((i-1)*0.09,0.05*(i%2===0?1:-1),0.02);g.add(pep);
      }
    }else if(theme==="shark"){
      const hull=new THREE.Mesh(new THREE.ConeGeometry(0.18,0.72,8),mainM);hull.rotation.x=-Math.PI/2;g.add(hull);
      const fin=new THREE.Mesh(new THREE.BoxGeometry(0.03,0.24,0.16),mainM);fin.position.set(0,0.16,0);fin.rotation.x=-0.4;g.add(fin);
    }else{
      // Objeto 3D composto único para qualquer outra palavra
      const s=seed||1;
      const p1=new THREE.Mesh((s%2===0)?new THREE.BoxGeometry(0.28,0.28,0.28):new THREE.DodecahedronGeometry(0.18,0),mainM);
      p1.rotation.z=-Math.PI/2;g.add(p1);
      const p2=new THREE.Mesh(new THREE.BoxGeometry(0.12,0.12,0.42),detailM);
      g.add(p2);
    }
    return g;
  }

  const weapons=[];
  let weaponIdx=0;

  function registerWeapon(spec){
    const grp=new THREE.Group();
    const bodyMat=new THREE.MeshStandardMaterial({color:spec.metalHex||0x1b2026,metalness:0.7,roughness:0.35});
    const accentMat=new THREE.MeshStandardMaterial({color:spec.accentHex||0x5b3a24,roughness:0.78});
    const bladeM=new THREE.MeshStandardMaterial({color:spec.bladeHex||0xcbd5e1,metalness:0.85,roughness:0.22});

    if(spec.kind==="melee"){
      const hilt=new THREE.Mesh(new THREE.BoxGeometry(0.045,0.045,0.16),accentMat);hilt.position.set(0,0,-0.04);grp.add(hilt);
      if(spec.isAxe){
        const shaft=new THREE.Mesh(new THREE.CylinderGeometry(0.024,0.028,0.56,8),accentMat);shaft.rotation.x=Math.PI/2;shaft.position.set(0,0,-0.22);grp.add(shaft);
        const axeHead=new THREE.Mesh(new THREE.BoxGeometry(0.035,0.18,0.14),bladeM);axeHead.position.set(0,0.02,-0.46);grp.add(axeHead);
      }else{
        const blade=new THREE.Mesh(new THREE.BoxGeometry(0.022,0.048,spec.bladeLen||0.28),bladeM);blade.position.set(0,0,-0.12-(spec.bladeLen||0.28)/2);grp.add(blade);
      }
    }else{
      const barrelLen=spec.barrelLen||0.34;
      if(spec.isGatling){
        for(let bIdx=0;bIdx<4;bIdx++){
          const ang=(bIdx/4)*Math.PI*2;
          const b=new THREE.Mesh(new THREE.CylinderGeometry(0.022,0.022,barrelLen,8),bodyMat);
          b.rotation.x=Math.PI/2;b.position.set(Math.cos(ang)*0.045,0.02+Math.sin(ang)*0.045,-barrelLen/2);grp.add(b);
        }
      }else if(spec.doubleBarrel){
        [-0.028,0.028].forEach(bx=>{
          const b=new THREE.Mesh(new THREE.BoxGeometry(0.04,0.045,barrelLen),bodyMat);b.position.set(bx,0.025,-barrelLen/2);grp.add(b);
        });
      }else{
        const b=new THREE.Mesh(new THREE.BoxGeometry(0.048,0.058,barrelLen),bodyMat);b.position.set(0,0.02,-barrelLen/2);grp.add(b);
      }
      if(spec.hasStock){
        const st=new THREE.Mesh(new THREE.BoxGeometry(0.058,0.088,0.32),accentMat);st.position.set(0,-0.01,0.14);grp.add(st);
      }else{
        const gr=new THREE.Mesh(new THREE.BoxGeometry(0.044,0.1,0.06),bodyMat);gr.position.set(0,-0.04,0);gr.rotation.x=-0.2;grp.add(gr);
      }
      if(spec.hasScope){
        const sc=new THREE.Mesh(new THREE.CylinderGeometry(0.022,0.022,0.16,8),bodyMat);sc.rotation.x=Math.PI/2;sc.position.set(0,0.065,-barrelLen*0.35);grp.add(sc);
      }
    }

    const muzzleRef=new THREE.Object3D();
    muzzleRef.position.set(0,0.02,-(spec.kind==="melee"?0.25:(spec.barrelLen||0.34)));
    grp.add(muzzleRef);grp.visible=false;armR.hand.add(grp);

    weapons.push({
      name:spec.name,kind:spec.kind||"gun",isCustom:!!spec.isCustom,
      seed:spec.seed||1,isTwoHanded:!!spec.isTwoHanded,
      pellets:spec.pellets||1,spread:spec.spread||0,ammo:spec.ammo||12,maxAmmo:spec.maxAmmo||12,
      reserve:spec.reserve||36,dmg:spec.dmg||45,cd:spec.cd||220,range:spec.range||48,
      tracerHex:spec.tracerHex||0xfff3b0,projTheme:spec.projTheme||"custom",
      group:grp,muzzleRef
    });
  }

  registerWeapon({name:"PISTOLA",kind:"gun",isCustom:false,barrelLen:0.24,hasStock:false,ammo:12,maxAmmo:12,reserve:36,dmg:45,cd:210,range:48,tracerHex:0xfff3b0,projTheme:"orb"});
  registerWeapon({name:"RIFLE DE CAÇA",kind:"gun",isCustom:false,barrelLen:0.66,hasStock:true,hasScope:true,isTwoHanded:true,ammo:5,maxAmmo:5,reserve:15,dmg:95,cd:520,range:65,tracerHex:0xffb703,projTheme:"orb"});
  registerWeapon({name:"FACA (CORPO A CORPO)",kind:"melee",isCustom:false,bladeLen:0.22,ammo:99,maxAmmo:99,reserve:99,dmg:50,cd:340,range:2.7});

  function synthesizeAnyWeapon(rawText){
    const txt=(rawText||"").toLowerCase().trim();
    if(!txt)return null;
    const seed=hashText(txt);

    const isMelee=/^faca\b|^machado\b|^espada\b|^katana\b|^canivete\b|^porrete\b|^martelo\b|^lamina\b|^lâmina\b/.test(txt);
    const isAxe=/machado|martelo|porrete/.test(txt);
    const isGatling=/metralh|minigun|gatling|rajada|automatic|automát|rapid|rápid/.test(txt);
    const isShotgun=/escopeta|shotgun|12|cano duplo|dispers/.test(txt);
    const isSniper=/sniper|precis|rifle|fuzil|carabina|mira/.test(txt);
    const isHeavy=/pesad|mega|titan|gigant|brutal|suprem|monstr|rei|deus|canhao|canhão/.test(txt);

    let projTheme="custom";
    if(/gato|gatinh|felin|mia/.test(txt))projTheme="cat";
    else if(/elefant|mamute|paquiderme/.test(txt))projTheme="elephant";
    else if(/pizza|queijo|pepperoni/.test(txt))projTheme="pizza";
    else if(/tubarao|tubarão|peixe|orca/.test(txt))projTheme="shark";

    const palette=[0xf59e0b,0xff595e,0x8ac926,0x38bdf8,0xa855f7,0xf97316,0x4ade80,0xf43f5e];
    let tracerHex=palette[seed%palette.length];
    if(projTheme==="cat")tracerHex=0xf59e0b;
    else if(/fogo|chama|incend|vermelh|sangue/.test(txt))tracerHex=0xff595e;
    else if(/laser|plasma|raio|azul|eletric|elétric|gelo/.test(txt))tracerHex=0x38bdf8;
    else if(/verde|toxico|tóxic|acido|ácido|veneno|limo/.test(txt))tracerHex=0x4ade80;
    else if(/ouro|dourad|sol|luz/.test(txt))tracerHex=0xfacc15;

    const metalHex=0x252b30,accentHex=0x6f4526;
    const title=rawText.trim().toUpperCase().slice(0,28)||"INVENCÃO IA";

    if(isMelee){
      return {
        name:title,kind:"melee",isCustom:true,seed,isAxe,bladeLen:isAxe?0.38:0.32,
        metalHex,accentHex,bladeHex:tracerHex,
        dmg:isHeavy||isAxe?95:68,cd:isAxe?420:240,range:isAxe?3.2:2.8
      };
    }

    const pellets=isShotgun?(isHeavy?8:6):1;
    const spread=isShotgun?0.095:(isGatling?0.04:0.012);
    const dmg=isShotgun?32:(isSniper?115:(isGatling?42:(isHeavy?95:64)));
    const cd=isGatling?110:(isSniper?520:(isShotgun?460:(isHeavy?340:200)));
    const maxAmmo=isGatling?40:(isSniper?8:(isShotgun?8:16));
    const hasStock=isGatling||isSniper||isShotgun||isHeavy||projTheme!=="custom";

    return {
      name:title,kind:"gun",isCustom:true,seed,isGatling,
      doubleBarrel:/cano duplo|duplo/.test(txt),
      barrelLen:isSniper?0.74:(isGatling?0.56:(isShotgun?0.52:0.34)),
      hasStock,hasScope:isSniper,isTwoHanded:hasStock,
      pellets,spread,ammo:maxAmmo,maxAmmo,reserve:maxAmmo*4,
      dmg,cd,range:isSniper?75:(isShotgun?28:56),
      metalHex,accentHex,tracerHex,projTheme
    };
  }

  let infected=[],tracers=[],projectiles=[];
  let hp=100,medkits=1,flashlightOn=false,reloading=false,playing=false,crafting=false,roundOver=false,aiming=false,stealth=false,listenMode=false;
  let px=0,pz=44,py=0,yaw=0,pitch=0.14,walkPhase=0,lastShot=0,meleeSwing=0,flashTimer=0;
  let keys={},lastMX=null,lastMY=null,locked=false;

  const AudioCtx=window.AudioContext||window.webkitAudioContext;let actx=null;
  function sfx(freq,dur,type="triangle",vol=0.14){
    try{
      if(!actx)actx=new AudioCtx();if(actx.state==="suspended")actx.resume();
      const n=actx.currentTime,o=actx.createOscillator(),g=actx.createGain();
      o.type=type;o.frequency.setValueAtTime(freq,n);o.frequency.exponentialRampToValueAtTime(Math.max(55,freq*0.4),n+dur);
      g.gain.setValueAtTime(vol,n);g.gain.exponentialRampToValueAtTime(0.008,n+dur);
      o.connect(g);g.connect(actx.destination);o.start(n);o.stop(n+dur);
    }catch(e){}
  }

  function showBanner(msg,ms=1400){banner.innerHTML=msg;banner.style.display="block";setTimeout(()=>banner.style.display="none",ms);}
  function syncHudCounters(){medCount.textContent=medkits;hpVal.textContent=hp;}

  function syncWeaponUI(){
    const w=weapons[weaponIdx];if(!w)return;
    weapName.textContent=`[${weaponIdx+1}] ${w.name}`;
    if(w.kind==="melee"){ammoVal.textContent="∞";resVal.textContent="CORPO A CORPO";}
    else{ammoVal.textContent=w.ammo;resVal.textContent=w.reserve;}
    weapons.forEach((item,idx)=>{item.group.visible=(idx===weaponIdx);});
  }

  function selectWeapon(idx){
    if(idx<0||idx>=weapons.length||idx===weaponIdx)return;
    weaponIdx=idx;reloading=false;syncWeaponUI();
  }

  function openCraftModal(){
    if(!playing||roundOver)return;
    crafting=true;aiming=false;craftModal.style.display="flex";
    if(document.pointerLockElement)document.exitPointerLock();
    setTimeout(()=>craftInput.focus(),30);
  }
  function closeCraftModal(){crafting=false;craftModal.style.display="none";if(playing)lockScreenAndPointer();}

  function submitCraft(){
    const spec=synthesizeAnyWeapon(craftInput.value);
    if(!spec){showBanner("Escreva o que a IA deve construir!",1100);return;}
    registerWeapon(spec);weaponIdx=weapons.length-1;reloading=false;syncWeaponUI();
    craftInput.value="";closeCraftModal();
    sfx(620,0.16,"triangle",0.18);
    showBanner(`IA CONSTRUIU: ${spec.name} (Tecla ${weaponIdx+1})`,1500);
  }

  craftGo.addEventListener("click",submitCraft);
  craftCancel.addEventListener("click",closeCraftModal);
  craftInput.addEventListener("keydown",function(e){
    e.stopPropagation();
    if(e.key==="Enter"){e.preventDefault();submitCraft();}
    if(e.key==="Escape"){e.preventDefault();closeCraftModal();}
  });

  function createInfected(kind,x,z){
    const isClicker=kind==="clicker",g=new THREE.Group();
    const skinHex=isClicker?0x6c6258:0x8a7968;
    const skinMat=new THREE.MeshStandardMaterial({color:skinHex,roughness:0.86,emissive:0x000000});
    const tornMat=new THREE.MeshStandardMaterial({color:isClicker?0x362b25:0x343a32,roughness:0.92,emissive:0x000000});
    const torso=new THREE.Mesh(new THREE.BoxGeometry(0.68,0.92,0.38),tornMat);torso.position.set(0,1.22,0.04);torso.rotation.x=-0.18;torso.castShadow=true;
    const headPivot=new THREE.Group();headPivot.position.set(0,1.88,-0.14);
    const lowerHead=new THREE.Mesh(new THREE.BoxGeometry(0.36,0.22,0.36),skinMat);lowerHead.position.y=-0.08;lowerHead.castShadow=true;headPivot.add(lowerHead);
    const mats=[skinMat,tornMat];

    if(isClicker){
      const fungMat1=new THREE.MeshStandardMaterial({color:0x965c34,roughness:0.75,emissive:0x1a0800});
      const fungMat2=new THREE.MeshStandardMaterial({color:0xd9822b,roughness:0.68,emissive:0x220c00});
      mats.push(fungMat1,fungMat2);
      const fPlateL=new THREE.Mesh(new THREE.BoxGeometry(0.24,0.38,0.32),fungMat1);fPlateL.position.set(-0.16,0.16,-0.04);fPlateL.rotation.z=0.32;fPlateL.rotation.y=0.15;fPlateL.castShadow=true;headPivot.add(fPlateL);
      const fPlateR=new THREE.Mesh(new THREE.BoxGeometry(0.24,0.38,0.32),fungMat1);fPlateR.position.set(0.16,0.16,-0.04);fPlateR.rotation.z=-0.32;fPlateR.rotation.y=-0.15;fPlateR.castShadow=true;headPivot.add(fPlateR);
      const crest=new THREE.Mesh(new THREE.DodecahedronGeometry(0.24,0),fungMat2);crest.position.set(0,0.34,-0.02);crest.castShadow=true;headPivot.add(crest);
      const clickerMouth=new THREE.Mesh(new THREE.BoxGeometry(0.14,0.065,0.03),new THREE.MeshBasicMaterial({color:0x290707}));clickerMouth.position.set(0,-0.1,-0.185);headPivot.add(clickerMouth);
      const shoulderFungL=new THREE.Mesh(new THREE.DodecahedronGeometry(0.18,0),fungMat1);shoulderFungL.position.set(-0.35,1.52,-0.06);torso.add(shoulderFungL);
      const shoulderFungR=new THREE.Mesh(new THREE.DodecahedronGeometry(0.18,0),fungMat1);shoulderFungR.position.set(0.35,1.52,-0.06);torso.add(shoulderFungR);
    }else{
      const rHead=new THREE.Mesh(new THREE.SphereGeometry(0.18,12,10),skinMat);rHead.position.set(0,0.1,0);rHead.castShadow=true;headPivot.add(rHead);
      const rFace=new THREE.Group();rFace.rotation.y=Math.PI;
      addFaceFeatures(rFace,{eyeY:0.12,eyeSpread:0.062,eyeZ:0.165,irisColor:0xb91c1c,browColor:0x3f2318,lipColor:0x7f1d1d,mouthY:0.02,mouthW:0.085,mouthH:0.028,openMouth:true,browTilt:-0.2,skinColor:skinHex});
      headPivot.add(rFace);
    }
    g.add(torso,headPivot);
    const legL=new THREE.Mesh(new THREE.BoxGeometry(0.22,0.78,0.24),tornMat);legL.position.set(-0.18,0.39,0);
    const legR=new THREE.Mesh(new THREE.BoxGeometry(0.22,0.78,0.24),tornMat);legR.position.set(0.18,0.39,0);
    const armL=new THREE.Mesh(new THREE.BoxGeometry(0.17,0.68,0.17),skinMat);armL.position.set(-0.42,1.24,-0.24);armL.rotation.x=-0.55;
    const armR=new THREE.Mesh(new THREE.BoxGeometry(0.17,0.68,0.17),skinMat);armR.position.set(0.42,1.24,-0.24);armR.rotation.x=-0.55;
    g.add(legL,legR,armL,armR);g.position.set(x,0,z);scene.add(g);
    return {kind,mesh:g,legL,legR,armL,armR,x,z,hp:isClicker?125:65,alive:true,alerted:false,investigateX:null,investigateZ:null,stunT:0,dir:Math.random()*Math.PI*2,moveT:0.8,phase:Math.random()*6,atkCd:1.0,clickCd:1.6,mats};
  }

  function updateInfectedCount(){
    const alive=infected.filter(i=>i.alive).length;remCount.textContent=alive;
    if(playing&&!roundOver&&alive===0){roundOver=true;showBanner("CIDADE LIMPA — Nova Ondada...",1400);setTimeout(()=>resetEncounter(),1400);}
  }

  function resetEncounter(msg){
    infected.forEach(i=>scene.remove(i.mesh));infected=[];
    tracers.forEach(t=>scene.remove(t.line));tracers=[];
    projectiles.forEach(p=>scene.remove(p.mesh));projectiles=[];
    hp=100;medkits=1;reloading=false;roundOver=false;aiming=false;stealth=false;
    weapons[0].ammo=12;weapons[0].reserve=36;weapons[1].ammo=5;weapons[1].reserve=15;
    weaponIdx=0;syncWeaponUI();syncHudCounters();
    px=0;pz=44;py=0;yaw=0;pitch=0.14;ally.x=-2.2;ally.z=45.5;
    const spawns=[["runner",-18,-20],["runner",18,-20],["runner",-34,-12],["runner",34,-14],["runner",0,-34],["clicker",8,-28],["clicker",-18,20],["clicker",18,20],["clicker",54,-20]];
    spawns.forEach(s=>infected.push(createInfected(s[0],s[1],s[2])));
    updateInfectedCount();if(msg)showBanner(msg,1200);
  }

  function getFloorAt(x,z,curY){
    let bestY=0;
    for(let i=0;i<walkSurfaces.length;i++){
      const s=walkSurfaces[i];
      if(x>=s.minX&&x<=s.maxX&&z>=s.minZ&&z<=s.maxZ && s.topY<=curY+0.65 && s.topY>bestY)bestY=s.topY;
    }
    return bestY;
  }

  function canOccupy(x,z,curY=0,r=0.48){
    for(let i=0;i<colliders.length;i++){
      const b=colliders[i];
      if(curY+1.65<=b.minY || curY+0.15>=b.maxY)continue;
      if(x+r>b.minX&&x-r<b.maxX&&z+r>b.minZ&&z-r<b.maxZ)return false;
    }
    return true;
  }

  function isInTallGrass(x,z){
    for(let i=0;i<stealthZones.length;i++){const sz=stealthZones[i];if(Math.hypot(x-sz.x,z-sz.z)<=sz.r)return true;}
    return false;
  }

  function alertNoiseAt(nx,nz,radius){
    infected.forEach(inf=>{if(inf.alive && Math.hypot(inf.x-nx,inf.z-nz)<=radius){inf.alerted=true;inf.investigateX=nx;inf.investigateZ=nz;}});
  }

  function tryPickup(){
    for(let i=0;i<pickups.length;i++){
      const p=pickups[i];
      if(!p.collected && Math.hypot(px-p.x,pz-p.z)<2.1 && Math.abs(py-p.y)<1.4){
        p.collected=true;scene.remove(p.mesh);
        if(p.type==="med"){medkits++;syncHudCounters();showBanner("KIT MÉDICO COLETADO (+1)",1000);}
        else{weapons[0].reserve+=12;weapons[1].reserve+=5;syncWeaponUI();showBanner("MUNIÇÃO COLETADA",1000);}
        sfx(520,0.12,"sine",0.15);return;
      }
    }
  }

  function useMedkit(){
    if(medkits<=0||hp>=100)return;
    medkits--;hp=Math.min(100,hp+45);syncHudCounters();sfx(440,0.18,"sine",0.16);showBanner("CURA APLICADA (+45 HP)",1000);
  }

  function reload(){
    const w=weapons[weaponIdx];
    if(!w||w.kind==="melee"||reloading||w.ammo===w.maxAmmo||w.reserve<=0)return;
    reloading=true;
    setTimeout(()=>{const take=Math.min(w.maxAmmo-w.ammo,w.reserve);w.ammo+=take;w.reserve-=take;syncWeaponUI();reloading=false;},850);
  }

  function spawnShotTracer(startPos,endPos,colorHex=0xffe680){
    const geo=new THREE.BufferGeometry().setFromPoints([startPos.clone(),endPos.clone()]);
    const mat=new THREE.LineBasicMaterial({color:colorHex,transparent:true,opacity:1});
    const line=new THREE.Line(geo,mat);scene.add(line);tracers.push({line,mat,life:0.12});
  }

  function applyDamage(inf,dmg,knockback=0.55,stun=0.45){
    inf.hp-=dmg;inf.alerted=true;inf.investigateX=px;inf.investigateZ=pz;inf.stunT=stun;
    const ang=Math.atan2(inf.x-px,inf.z-pz);
    const nx=inf.x+Math.sin(ang)*knockback,nz=inf.z+Math.cos(ang)*knockback;
    if(canOccupy(nx,inf.z,0))inf.x=nx;if(canOccupy(inf.x,nz,0))inf.z=nz;
    sfx(390,0.07,"triangle",0.16);
    if(inf.hp<=0){inf.alive=false;scene.remove(inf.mesh);updateInfectedCount();}
  }

  function findInfectedFromObject(obj){
    let cur=obj;
    while(cur){const found=infected.find(i=>i.alive&&i.mesh===cur);if(found)return found;cur=cur.parent;}
    return null;
  }

  const raycaster=new THREE.Raycaster();
  function fireOrMelee(){
    const now=performance.now(),w=weapons[weaponIdx];
    if(!playing||crafting||roundOver||reloading||!w||now-lastShot<w.cd)return;

    if(w.kind==="melee"){
      lastShot=now;meleeSwing=1.0;sfx(290,0.12,"sawtooth",0.18);alertNoiseAt(px,pz,stealth?4.5:11.0);
      const fx=-Math.sin(yaw),fz=-Math.cos(yaw),lungeX=px+fx*0.55,lungeZ=pz+fz*0.55;
      if(canOccupy(lungeX,lungeZ,py)){px=lungeX;pz=lungeZ;}
      infected.forEach(inf=>{
        if(!inf.alive)return;
        const dx=inf.x-px,dz=inf.z-pz,dist=Math.hypot(dx,dz);
        if(dist<=w.range && ((dx/(dist||1))*fx+(dz/(dist||1))*fz)>0.2){
          const behindPlayer=Math.sin(yaw)*Math.sin(inf.dir)+Math.cos(yaw)*Math.cos(inf.dir)>0.35;
          if(stealth&&behindPlayer){applyDamage(inf,999,0.2,0.6);showBanner("ELIMINAÇÃO FURTIVA",750);}
          else{applyDamage(inf,w.dmg,0.75,0.55);}
        }
      });
      return;
    }

    if(w.ammo<=0){reload();return;}
    lastShot=now;w.ammo--;syncWeaponUI();if(w.ammo===0)reload();

    sfx(w.projTheme==="cat"?540:(w.isGatling?260:190),0.12,"sawtooth",0.22);
    alertNoiseAt(px,pz,w.range);

    const muzzleWorld=new THREE.Vector3();w.muzzleRef.getWorldPosition(muzzleWorld);
    muzzleFlash.position.copy(muzzleWorld);muzzleFlash.visible=true;flashTimer=0.05;

    const targets=[];infected.filter(i=>i.alive).forEach(i=>targets.push(i.mesh));
    for(let p=0;p<w.pellets;p++){
      const sx=(Math.random()-0.5)*w.spread,sy=(Math.random()-0.5)*w.spread;
      raycaster.setFromCamera(new THREE.Vector2(sx,sy),camera);
      const hits=raycaster.intersectObjects(targets,true);
      let endPoint=raycaster.ray.origin.clone().addScaledVector(raycaster.ray.direction,w.range);
      let hitInf=null;
      if(hits.length>0&&hits[0].distance<=w.range){
        endPoint=hits[0].point.clone();hitInf=findInfectedFromObject(hits[0].object);
      }

      if(w.isCustom){
        const pMesh=buildProjectileMesh(w.projTheme,w.tracerHex,w.seed);
        pMesh.position.copy(muzzleWorld);
        const dirVec=endPoint.clone().sub(muzzleWorld).normalize();
        pMesh.lookAt(endPoint);
        scene.add(pMesh);
        projectiles.push({mesh:pMesh,vel:dirVec.multiplyScalar(42),dmg:w.dmg,life:1.25,hitDone:false});
      }else{
        spawnShotTracer(muzzleWorld,endPoint,w.tracerHex);
        if(hitInf)applyDamage(hitInf,w.dmg,0.5,0.35);
      }
    }
  }

  btn.addEventListener("click",function(){
    playing=true;ov.style.display="none";hud.style.display="block";ret.style.display="block";
    lastMX=null;lastMY=null;resetEncounter("CIDADE DE SEATTLE — EXPLORAÇÃO ATIVA");lockScreenAndPointer();resizeViewport();window.focus();
  });
  fsBtn.addEventListener("click",function(){lockScreenAndPointer();resizeViewport();window.focus();});
  document.addEventListener("pointerlockchange",function(){locked=document.pointerLockElement===renderer.domElement;});
  document.addEventListener("fullscreenchange",resizeViewport);
  document.addEventListener("contextmenu",function(e){e.preventDefault();});
  document.addEventListener("wheel",function(e){if(!playing||crafting)return;selectWeapon((weaponIdx+(e.deltaY>0?1:weapons.length-1))%weapons.length);});
  document.addEventListener("mousemove",function(e){
    if(!playing||crafting)return;
    if(locked){yaw-=e.movementX*0.0022;pitch=Math.max(-0.55,Math.min(0.75,pitch+e.movementY*0.002));}
    else{if(lastMX!==null){yaw-=(e.clientX-lastMX)*0.004;pitch=Math.max(-0.55,Math.min(0.75,pitch+(e.clientY-lastMY)*0.0032));}lastMX=e.clientX;lastMY=e.clientY;}
  });
  document.addEventListener("mousedown",function(e){
    if(!playing||crafting||e.target===fsBtn)return;
    if(!locked)lockScreenAndPointer();if(e.button===0)fireOrMelee();if(e.button===2)aiming=true;
  });
  document.addEventListener("mouseup",function(e){if(e.button===2)aiming=false;});
  document.addEventListener("keydown",function(e){
    if(crafting)return;
    const k=e.key.toLowerCase();keys[k]=true;
    if(["arrowleft","arrowright","arrowup","arrowdown"," "].includes(k))e.preventDefault();
    if(k==="b"&&playing){openCraftModal();return;}
    if(k==="f")lockScreenAndPointer();
    if(k>="1"&&k<="9"){const idx=parseInt(k,10)-1;if(idx<weapons.length)selectWeapon(idx);}
    if(k==="e"&&playing)tryPickup();if(k==="h"&&playing)useMedkit();
    if(k==="l"&&playing){flashlightOn=!flashlightOn;flashlight.intensity=flashlightOn?2.4:0;}
    if(k==="c"||k==="control")stealth=true;if(k==="x")aiming=true;
    if(k==="q"){listenMode=!listenMode;listenTag.style.display=listenMode?"block":"none";}
    if(k==="r")reload();if(k===" "&&playing)fireOrMelee();
    if(k==="escape"&&playing&&!document.fullscreenElement){playing=false;ov.style.display="flex";hud.style.display="none";ret.style.display="none";}
  });
  document.addEventListener("keyup",function(e){
    const k=e.key.toLowerCase();keys[k]=false;
    if(k==="c"||k==="control"){if(!keys["c"]&&!keys["control"])stealth=false;}if(k==="x")aiming=false;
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

    for(let i=projectiles.length-1;i>=0;i--){
      const pr=projectiles[i];pr.life-=dt;
      pr.mesh.position.addScaledVector(pr.vel,dt);
      pr.mesh.rotation.z+=dt*8;
      if(!pr.hitDone){
        for(let j=0;j<infected.length;j++){
          const inf=infected[j];
          if(!inf.alive)continue;
          if(Math.hypot(pr.mesh.position.x-inf.x,pr.mesh.position.z-inf.z)<1.3 && Math.abs(pr.mesh.position.y-1.1)<1.35){
            pr.hitDone=true;applyDamage(inf,pr.dmg,0.7,0.35);break;
          }
        }
      }
      if(pr.hitDone || pr.life<=0){scene.remove(pr.mesh);projectiles.splice(i,1);}
    }

    if(playing&&!crafting&&!roundOver){
      if(keys["arrowleft"])yaw+=2.1*dt;if(keys["arrowright"])yaw-=2.1*dt;
      const fx=-Math.sin(yaw),fz=-Math.cos(yaw),rx=Math.cos(yaw),rz=-Math.sin(yaw);
      let mx=0,mz=0;
      if(keys["w"]||keys["arrowup"]){mx+=fx;mz+=fz;}if(keys["s"]||keys["arrowdown"]){mx-=fx;mz-=fz;}
      if(keys["d"]){mx+=rx;mz+=rz;}if(keys["a"]){mx-=rx;mz-=rz;}
      const len=Math.hypot(mx,mz),speed=stealth?3.5:7.4;
      if(len>0){mx=(mx/len)*speed*dt;mz=(mz/len)*speed*dt;walkPhase+=dt*(stealth?6:11);if(!stealth)alertNoiseAt(px,pz,8.5);}
      if(canOccupy(px+mx,pz,py))px+=mx;if(canOccupy(px,pz+mz,py))pz+=mz;
      py+=(getFloorAt(px,pz,py)-py)*Math.min(1,dt*14);

      let nearItem=null;
      for(let i=0;i<pickups.length;i++){
        const p=pickups[i];if(!p.collected && Math.hypot(px-p.x,pz-p.z)<2.1 && Math.abs(py-p.y)<1.4){nearItem=p;break;}
      }
      if(nearItem){promptTag.style.display="block";promptTag.textContent=nearItem.type==="med"?"Pressione [E] para coletar Kit Médico":"Pressione [E] para coletar Munição";}
      else{promptTag.style.display="none";}

      if(meleeSwing>0)meleeSwing=Math.max(0,meleeSwing-dt*5.5);
      playerGroup.position.set(px,py,pz);playerGroup.rotation.y=yaw;playerGroup.scale.y=stealth?0.76:1.0;
      headPivot.rotation.x=pitch*0.45;legL.rotation.x=Math.sin(walkPhase)*0.55;legR.rotation.x=-Math.sin(walkPhase)*0.55;

      const curW=weapons[weaponIdx];
      if(meleeSwing>0){armR.pivot.rotation.x=-1.65+meleeSwing*1.15;armR.pivot.rotation.y=-0.35;armL.pivot.rotation.x=-0.5;}
      else if(curW && curW.isTwoHanded){armR.pivot.rotation.x=-1.35;armR.pivot.rotation.y=-0.15;armL.pivot.rotation.x=-1.28;armL.pivot.rotation.y=0.42;}
      else{armR.pivot.rotation.x=aiming?-1.45:-1.25+Math.sin(walkPhase)*0.08;armR.pivot.rotation.y=-0.08;armL.pivot.rotation.x=-0.22-Math.sin(walkPhase)*0.22;armL.pivot.rotation.y=0;}

      const hiddenInGrass=stealth && isInTallGrass(px,pz);
      modeLabel.textContent=meleeSwing>0?"CORPO A CORPO":(aiming?"MIRANDO":(hiddenInGrass?"COBERTO (VEGETAÇÃO)":(stealth?"FURTIVO":"MOVENDO")));
      camera.fov+=((aiming?46:64)-camera.fov)*Math.min(1,dt*12);camera.updateProjectionMatrix();

      let camDist=aiming?2.4:4.5;const sideOffset=aiming?0.85:0.45;
      while(camDist>1.1){
        const testX=px-fx*camDist+rx*sideOffset,testZ=pz-fz*camDist+rz*sideOffset;
        if(canOccupy(testX,testZ,py,0.25))break;camDist-=0.4;
      }
      camera.position.lerp(new THREE.Vector3(px-fx*camDist+rx*sideOffset,py+(stealth?1.54:2.22)+Math.sin(pitch)*1.4,pz-fz*camDist+rz*sideOffset),Math.min(1,dt*14));
      camera.lookAt(px+fx*8+rx*sideOffset,py+1.52-Math.sin(pitch)*2.2,pz+fz*8+rz*sideOffset);

      let nearestThreat=null,nearestDist=24;
      infected.forEach(inf=>{if(!inf.alive)return;const d=Math.hypot(inf.x-ally.x,inf.z-ally.z);if(d<nearestDist){nearestDist=d;nearestThreat=inf;}});
      if(nearestThreat){
        allyStatus.textContent="COBRINDO";ally.dir=Math.atan2(-(nearestThreat.x-ally.x),-(nearestThreat.z-ally.z));ally.shootCd-=dt;
        if(ally.shootCd<=0 && nearestDist<18){
          ally.shootCd=1.05;spawnShotTracer(new THREE.Vector3(ally.x,1.35,ally.z),new THREE.Vector3(nearestThreat.x,1.25,nearestThreat.z),0x93c5fd);
          applyDamage(nearestThreat,28,0.3,0.25);
        }
      }else{
        allyStatus.textContent="EM PATRULHA";
        const adx=(px-fx*2.2-rx*1.4)-ally.x,adz=(pz-fz*2.2-rz*1.4)-ally.z,adist=Math.hypot(adx,adz);
        if(adist>1.0){
          const asp=Math.min(7.2,adist*2.6),anx=ally.x+(adx/adist)*asp*dt,anz=ally.z+(adz/adist)*asp*dt;
          if(canOccupy(anx,ally.z,0,0.4))ally.x=anx;if(canOccupy(ally.x,anz,0,0.4))ally.z=anz;
          ally.dir=Math.atan2(-adx,-adz);ally.phase+=dt*10;
        }
      }
      allyRig.group.position.set(ally.x,0,ally.z);allyRig.group.rotation.y=ally.dir;
      allyRig.legL.rotation.x=Math.sin(ally.phase)*0.5;allyRig.legR.rotation.x=-Math.sin(ally.phase)*0.5;

      scene.background.setHex(listenMode?0x111f1b:0x25332e);
      infected.forEach(inf=>{
        if(!inf.alive)return;
        const dx=px-inf.x,dz=pz-inf.z,dist=Math.hypot(dx,dz)||1;
        if(inf.kind==="runner"){
          const sightRange=hiddenInGrass?3.2:(stealth?6.8:17.5);
          if(dist<sightRange){inf.alerted=true;inf.investigateX=px;inf.investigateZ=pz;}
        }else{
          const clickerSens=stealth?3.4:11.5;
          if(dist<clickerSens){inf.alerted=true;inf.investigateX=px;inf.investigateZ=pz;}
          inf.clickCd-=dt;if(inf.alerted && inf.clickCd<=0 && dist<16){inf.clickCd=1.8;sfx(680,0.09,"square",0.07);}
        }
        inf.mats.forEach(m=>{m.emissive.setHex(listenMode?0xd97706:0x000000);m.emissiveIntensity=listenMode?0.75:0;});
        if(inf.stunT>0){inf.stunT-=dt;inf.mesh.position.set(inf.x,0,inf.z);return;}

        let moveDx=Math.cos(inf.dir),moveDz=Math.sin(inf.dir),spd=inf.kind==="clicker"?3.0:4.4;
        if(inf.alerted){
          const tx=(inf.investigateX!==null)?inf.investigateX:px,tz=(inf.investigateZ!==null)?inf.investigateZ:pz;
          const tdx=tx-inf.x,tdz=tz-inf.z,tdist=Math.hypot(tdx,tdz);
          if(tdist>0.6){moveDx=tdx/tdist;moveDz=tdz/tdist;spd=inf.kind==="clicker"?5.2:6.7;}
          else{inf.investigateX=null;inf.investigateZ=null;inf.alerted=false;}
        }else{inf.moveT-=dt;if(inf.moveT<=0){inf.dir+=Math.random()*1.8-0.9;inf.moveT=1.2+Math.random()*1.4;}}

        const nx=inf.x+moveDx*spd*dt,nz=inf.z+moveDz*spd*dt;
        if(canOccupy(nx,inf.z,0))inf.x=nx;else inf.dir+=1.35;
        if(canOccupy(inf.x,nz,0))inf.z=nz;else inf.dir+=1.35;

        inf.phase+=dt*(inf.alerted?13:7);
        inf.legL.rotation.x=Math.sin(inf.phase)*0.6;inf.legR.rotation.x=-Math.sin(inf.phase)*0.6;
        inf.armL.rotation.x=-0.55+Math.sin(inf.phase)*0.35;inf.armR.rotation.x=-0.55-Math.sin(inf.phase)*0.35;
        inf.mesh.position.set(inf.x,0,inf.z);inf.mesh.rotation.y=Math.atan2(-moveDx,-moveDz);

        inf.atkCd-=dt;
        if(dist<1.55&&inf.atkCd<=0){
          inf.atkCd=1.0;hp=Math.max(0,hp-(inf.kind==="clicker"?36:18));syncHudCounters();
          dmgTint.style.opacity=1;setTimeout(()=>dmgTint.style.opacity=0,140);sfx(150,0.18,"sawtooth",0.2);
          if(hp<=0){roundOver=true;showBanner("VOCÊ FOI ALCANÇADO! Reiniciando...",1400);setTimeout(()=>resetEncounter("NOVO ENCONTRO"),1400);}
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
