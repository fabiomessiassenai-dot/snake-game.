import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="TLOU2 Cidade 3D | Clickers Detalhados", page_icon="🌿", layout="wide")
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
#overlay p{color:#a3b18a;font-size:14px;line-height:1.65;max-width:810px}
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
  <h1>TLOU2 — ESTALADORES E CORREDORES</h1>
  <p>Estaladores com cabeça fúngica fendida e pústulas, Runners agressivos, casas e lojas acessíveis por dentro.<br>
  <b>1 / 2 / 3 / Scroll</b>: Pistola, Rifle ou Faca &nbsp;|&nbsp; <b>WASD</b>: Mover &nbsp;|&nbsp; <b>Mouse / Setas ← →</b>: Câmera<br>
  <b>C / Ctrl</b>: Furtivo &nbsp;|&nbsp; <b>Q</b>: Modo Escuta &nbsp;|&nbsp; <b>Botão Direito / X</b>: Mirar &nbsp;|&nbsp; <b>Clique / Espaço</b>: Atirar / Golpear</p>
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
  <div id="controlsTip"><b>1/2/3</b>: Armas &nbsp;|&nbsp; <b>WASD</b>: Mover &nbsp;|&nbsp; <b>C</b>: Furtivo &nbsp;|&nbsp; <b>Q</b>: Escuta &nbsp;|&nbsp; <b>Clique</b>: Atirar / Golpear</div>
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

  function makeRoadTex(){
    const c=document.createElement("canvas");c.width=256;c.height=256;const x=c.getContext("2d");
    x.fillStyle="#252d28";x.fillRect(0,0,256,256);
    for(let i=0;i<3400;i++){
      const r=Math.random();
      x.fillStyle=r<0.4?"rgba(68,98,52,0.34)":(r<0.72?"rgba(46,58,49,0.3)":"rgba(15,18,16,0.28)");
      x.fillRect(Math.random()*256,Math.random()*256,2+Math.random()*4,2+Math.random()*4);
    }
    x.strokeStyle="rgba(226,232,192,0.14)";x.lineWidth=3;
    x.setLineDash([20,16]);x.beginPath();x.moveTo(128,0);x.lineTo(128,256);x.stroke();x.setLineDash([]);
    const t=new THREE.CanvasTexture(c);t.wrapS=t.wrapT=THREE.RepeatWrapping;t.repeat.set(36,36);return t;
  }

  function makeSidewalkTex(){
    const c=document.createElement("canvas");c.width=256;c.height=256;const x=c.getContext("2d");
    x.fillStyle="#4c534d";x.fillRect(0,0,256,256);
    x.strokeStyle="rgba(20,24,20,0.38)";x.lineWidth=2;
    for(let i=0;i<=256;i+=64){
      x.beginPath();x.moveTo(i,0);x.lineTo(i,256);x.stroke();
      x.beginPath();x.moveTo(0,i);x.lineTo(256,i);x.stroke();
    }
    for(let i=0;i<900;i++){
      x.fillStyle=Math.random()<0.55?"rgba(66,96,48,0.28)":"rgba(25,29,25,0.2)";
      x.fillRect(Math.random()*256,Math.random()*256,3+Math.random()*5,3+Math.random()*5);
    }
    const t=new THREE.CanvasTexture(c);t.wrapS=t.wrapT=THREE.RepeatWrapping;t.repeat.set(4,4);return t;
  }

  function makeFacadeTex(baseHex,isStore){
    const c=document.createElement("canvas");c.width=256;c.height=256;const x=c.getContext("2d");
    x.fillStyle=baseHex;x.fillRect(0,0,256,256);
    x.strokeStyle="rgba(18,22,18,0.35)";x.lineWidth=2;
    if(!isStore){
      for(let y=0;y<256;y+=16){x.beginPath();x.moveTo(0,y);x.lineTo(256,y);x.stroke();}
    }else{
      for(let xx=0;xx<=256;xx+=64){x.beginPath();x.moveTo(xx,0);x.lineTo(xx,256);x.stroke();}
    }
    const grad=x.createLinearGradient(0,256,0,50);
    grad.addColorStop(0,"rgba(52,86,40,0.82)");
    grad.addColorStop(0.55,"rgba(68,98,52,0.32)");
    grad.addColorStop(1,"rgba(52,86,40,0)");
    x.fillStyle=grad;x.fillRect(0,0,256,256);
    for(let i=0;i<350;i++){
      x.fillStyle=Math.random()<0.6?"rgba(64,96,48,0.26)":"rgba(26,30,24,0.22)";
      x.fillRect(Math.random()*256,80+Math.random()*176,4+Math.random()*8,3+Math.random()*6);
    }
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
  renderer.shadowMap.enabled=true;
  renderer.shadowMap.type=THREE.PCFSoftShadowMap;
  renderer.toneMapping=THREE.ACESFilmicToneMapping;
  renderer.toneMappingExposure=1.06;
  root.appendChild(renderer.domElement);

  scene.add(new THREE.HemisphereLight(0xb7c9b0,0x1a221c,0.95));
  const sun=new THREE.DirectionalLight(0xe6edd8,1.2);
  sun.position.set(40,56,32);sun.castShadow=true;
  sun.shadow.mapSize.width=1024;sun.shadow.mapSize.height=1024;
  sun.shadow.camera.left=-80;sun.shadow.camera.right=80;
  sun.shadow.camera.top=80;sun.shadow.camera.bottom=-80;
  scene.add(sun);

  const ground=new THREE.Mesh(
    new THREE.PlaneGeometry(CITY_HALF*2,CITY_HALF*2),
    new THREE.MeshStandardMaterial({map:makeRoadTex(),bumpMap:makeRoadTex(),bumpScale:0.06,roughness:0.9})
  );
  ground.rotation.x=-Math.PI/2;ground.receiveShadow=true;scene.add(ground);

  const sidewalkMat=new THREE.MeshStandardMaterial({map:makeSidewalkTex(),roughness:0.88});
  const roofMat=new THREE.MeshStandardMaterial({color:0x343f39,roughness:0.88});
  const trimMat=new THREE.MeshStandardMaterial({color:0x4b4237,roughness:0.86});
  const winMat=new THREE.MeshStandardMaterial({color:0x10171a,roughness:0.2,metalness:0.5});
  const mossBushMat=new THREE.MeshStandardMaterial({color:0x3b6332,roughness:0.9});
  const vineMat=new THREE.MeshStandardMaterial({color:0x4b773c,roughness:0.85});
  const poleMat=new THREE.MeshStandardMaterial({color:0x2a3135,metalness:0.65,roughness:0.45});
  const signMat=new THREE.MeshStandardMaterial({color:0x5e4d3b,roughness:0.82});
  const carRustMat=new THREE.MeshStandardMaterial({color:0x4f3d34,roughness:0.84,metalness:0.25});
  const carMossMat=new THREE.MeshStandardMaterial({color:0x3c5e32,roughness:0.9});
  const colliders=[];

  function addCollider(x,z,bw,bd){
    colliders.push({minX:x-bw/2,maxX:x+bw/2,minZ:z-bd/2,maxZ:z+bd/2});
  }

  function addWallSeg(x,y,z,bw,bh,bd,mat,collide=true){
    const m=new THREE.Mesh(new THREE.BoxGeometry(bw,bh,bd),mat);
    m.position.set(x,y,z);m.castShadow=true;m.receiveShadow=true;scene.add(m);
    if(collide)addCollider(x,z,bw,bd);
    return m;
  }

  function addSidewalkBlock(x,z,w,d){
    const slab=new THREE.Mesh(new THREE.BoxGeometry(w,0.14,d),sidewalkMat);
    slab.position.set(x,0.07,z);slab.receiveShadow=true;scene.add(slab);
  }

  function addBuilding(cx,cz,w,h,d,colorHex,isShop=false,rotY=0){
    const wMat=new THREE.MeshStandardMaterial({
      map:makeFacadeTex(colorHex,isShop),
      bumpMap:makeFacadeTex(colorHex,isShop),
      bumpScale:0.05,
      roughness:0.88
    });
    const t=0.45,doorGap=3.4,sideW=(w-doorGap)/2;

    function placeWall(lx,ly,lz,bw,bh,bd,collide=true,mat=wMat){
      const cos=Math.cos(rotY),sin=Math.sin(rotY);
      const wx=cx+lx*cos+lz*sin;
      const wz=cz-lx*sin+lz*cos;
      const effW=Math.abs(bw*cos)+Math.abs(bd*sin);
      const effD=Math.abs(bw*sin)+Math.abs(bd*cos);
      const m=new THREE.Mesh(new THREE.BoxGeometry(bw,bh,bd),mat);
      m.position.set(wx,ly,wz);m.rotation.y=rotY;m.castShadow=true;m.receiveShadow=true;scene.add(m);
      if(collide)addCollider(wx,wz,effW,effD);
    }

    placeWall(0,h/2,-d/2,w,h,t,true);
    placeWall(-w/2,h/2,0,t,h,d,true);
    placeWall(w/2,h/2,0,t,h,d,true);
    placeWall(-doorGap/2-sideW/2,h/2,d/2,sideW,h,t,true);
    placeWall(doorGap/2+sideW/2,h/2,d/2,sideW,h,t,true);
    placeWall(0,h-0.55,d/2,doorGap,1.1,t,false);

    placeWall(-w/2-0.03,h*0.56,-d*0.15,0.12,1.2,1.3,false,winMat);
    placeWall(w/2+0.03,h*0.56,d*0.12,0.12,1.2,1.3,false,winMat);

    const roof=new THREE.Mesh(new THREE.ConeGeometry(Math.max(w,d)*0.76,1.8,4),roofMat);
    roof.rotation.y=Math.PI/4+rotY;roof.position.set(cx,h+0.9,cz);roof.castShadow=true;scene.add(roof);

    if(isShop){
      placeWall(0,h+0.35,d/2+0.32,w*0.78,0.78,0.22,false,signMat);
      placeWall(0,2.75,d/2+0.75,w*0.85,0.14,1.3,false,roofMat);
      placeWall(-1.8,0.55,-d*0.2,3.4,1.1,0.95,true,trimMat);
      placeWall(2.1,0.85,-d*0.25,1.2,1.7,1.0,true,trimMat);
    }else{
      placeWall(1.7,0.45,-d*0.2,2.4,0.9,1.0,true,trimMat);
      placeWall(-2.0,0.45,d*0.15,1.5,0.9,0.9,true,trimMat);
    }

    const ivy=new THREE.Mesh(new THREE.DodecahedronGeometry(1.4,1),vineMat);
    ivy.position.set(cx+(-w/2+0.5)*Math.cos(rotY)+(d/2+0.4)*Math.sin(rotY),1.05,cz-(-w/2+0.5)*Math.sin(rotY)+(d/2+0.4)*Math.cos(rotY));
    ivy.castShadow=true;scene.add(ivy);
  }

  function addAbandonedCar(x,z,rotY=0){
    const car=new THREE.Group();
    const body=new THREE.Mesh(new THREE.BoxGeometry(2.05,0.78,4.2),carRustMat);
    body.position.y=0.68;body.castShadow=true;body.receiveShadow=true;car.add(body);
    const cabin=new THREE.Mesh(new THREE.BoxGeometry(1.75,0.62,2.0),winMat);
    cabin.position.set(0,1.34,-0.2);cabin.castShadow=true;car.add(cabin);
    const mossPatch=new THREE.Mesh(new THREE.DodecahedronGeometry(0.9,1),carMossMat);
    mossPatch.position.set(-0.4,1.55,-0.1);car.add(mossPatch);
    car.position.set(x,0,z);car.rotation.y=rotY;scene.add(car);
    const cos=Math.abs(Math.cos(rotY)),sin=Math.abs(Math.sin(rotY));
    addCollider(x,z,2.1*cos+4.2*sin,2.1*sin+4.2*cos);
  }

  function addStreetLamp(x,z,rotY=0){
    const g=new THREE.Group();
    const post=new THREE.Mesh(new THREE.CylinderGeometry(0.1,0.14,5.0,8),poleMat);
    post.position.y=2.5;post.castShadow=true;g.add(post);
    const arm=new THREE.Mesh(new THREE.BoxGeometry(1.15,0.1,0.1),poleMat);
    arm.position.set(0.48,4.95,0);g.add(arm);
    const bulb=new THREE.Mesh(new THREE.BoxGeometry(0.36,0.12,0.22),new THREE.MeshStandardMaterial({color:0xfde68a,emissive:0xd97706,emissiveIntensity:0.4}));
    bulb.position.set(0.92,4.88,0);g.add(bulb);
    g.position.set(x,0,z);g.rotation.y=rotY;scene.add(g);
    addCollider(x,z,0.45,0.45);
  }

  function addTree(x,z,scale=1){
    const tree=new THREE.Group();
    const trunk=new THREE.Mesh(
      new THREE.CylinderGeometry(0.32*scale,0.52*scale,3.6*scale,8),
      new THREE.MeshStandardMaterial({color:0x3d3126,roughness:0.95})
    );
    trunk.position.y=1.8*scale;trunk.castShadow=true;tree.add(trunk);
    const c1=new THREE.Mesh(new THREE.DodecahedronGeometry(2.6*scale,1),mossBushMat);
    c1.position.y=4.3*scale;c1.castShadow=true;tree.add(c1);
    const c2=new THREE.Mesh(new THREE.DodecahedronGeometry(1.95*scale,1),vineMat);
    c2.position.set(1.1*scale,3.7*scale,0.7*scale);c2.castShadow=true;tree.add(c2);
    tree.position.set(x,0,z);scene.add(tree);
    addCollider(x,z,1.1*scale,1.1*scale);
  }

  for(let i=0;i<140;i++){
    const gx=(Math.random()-0.5)*(CITY_HALF*1.82);
    const gz=(Math.random()-0.5)*(CITY_HALF*1.82);
    const tuft=new THREE.Mesh(
      new THREE.ConeGeometry(0.35+Math.random()*0.5,0.35+Math.random()*0.45,5),
      Math.random()<0.5?mossBushMat:vineMat
    );
    tuft.position.set(gx,0.18,gz);tuft.rotation.y=Math.random()*Math.PI*2;scene.add(tuft);
  }

  addWallSeg(0,3,-CITY_HALF,CITY_HALF*2,6,2,mossBushMat,true);
  addWallSeg(0,3,CITY_HALF,CITY_HALF*2,6,2,mossBushMat,true);
  addWallSeg(-CITY_HALF,3,0,2,6,CITY_HALF*2,mossBushMat,true);
  addWallSeg(CITY_HALF,3,0,2,6,CITY_HALF*2,mossBushMat,true);

  [[-18,-18],[18,-18],[-18,18],[18,18],[-54,-18],[54,-18],[-54,18],[54,18],[-18,-54],[18,-54],[-18,54],[18,54]].forEach(b=>{
    addSidewalkBlock(b[0],b[1],22,22);
  });

  addBuilding(-18,-20,10.5,4.4,9.5,"#7f6a52",false,0);
  addBuilding(18,-20,11.5,4.4,9.5,"#6d5d4b",true,0);
  addBuilding(-18,20,11.0,4.4,9.5,"#7a654e",true,Math.PI);
  addBuilding(18,20,10.5,4.4,9.5,"#655849",false,Math.PI);

  addBuilding(-54,-20,11.5,4.6,9.5,"#74614c",true,0);
  addBuilding(54,-20,10.5,4.4,9.5,"#7c6750",false,0);
  addBuilding(-54,20,10.5,4.4,9.5,"#6c5c49",false,Math.PI);
  addBuilding(54,20,11.5,4.6,9.5,"#7b6651",true,Math.PI);

  addBuilding(-18,-56,11.0,4.4,9.5,"#78644e",false,0);
  addBuilding(18,-56,11.5,4.6,9.5,"#695a49",true,0);
  addBuilding(-18,56,11.5,4.6,9.5,"#725f4a",true,Math.PI);
  addBuilding(18,56,10.5,4.4,9.5,"#7e6953",false,Math.PI);

  addAbandonedCar(-6,-14,0.12);
  addAbandonedCar(6,24,-0.08);
  addAbandonedCar(-34,-8,Math.PI/2+0.06);
  addAbandonedCar(34,10,-Math.PI/2-0.05);
  addAbandonedCar(5,-44,0.04);

  [[-7,-24],[7,-24],[-7,24],[7,24],[-27,-7],[-27,7],[27,-7],[27,7],[-41,-26],[41,-26],[-41,26],[41,26]].forEach((p,idx)=>{
    addStreetLamp(p[0],p[1],idx%2===0?0:Math.PI);
  });
  addTree(-9,-9,1.2);addTree(9,-9,1.1);addTree(-9,9,1.15);addTree(9,9,1.25);
  addTree(-26,-38,1.2);addTree(26,-38,1.1);addTree(-26,38,1.15);addTree(26,38,1.2);

  // Ellie em 3ª pessoa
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
  const bun=new THREE.Mesh(new THREE.SphereGeometry(0.085,8,8),hairMat);
  bun.position.set(0,0.14,-0.17);headPivot.add(bun);
  playerGroup.add(headPivot);

  const pack=new THREE.Mesh(new THREE.BoxGeometry(0.38,0.52,0.18),packMat);
  pack.position.set(0,1.28,-0.22);pack.castShadow=true;playerGroup.add(pack);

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

  function makeArm(xPos){
    const pivot=new THREE.Group();pivot.position.set(xPos,1.5,0);
    const sleeve=new THREE.Mesh(new THREE.BoxGeometry(0.13,0.24,0.14),greyShirtMat);
    sleeve.position.y=-0.11;sleeve.castShadow=true;pivot.add(sleeve);
    const forearm=new THREE.Mesh(new THREE.BoxGeometry(0.11,0.28,0.12),skinMat);
    forearm.position.y=-0.34;forearm.castShadow=true;pivot.add(forearm);
    const hand=new THREE.Group();hand.position.set(0,-0.48,0.02);pivot.add(hand);
    return {pivot,hand};
  }
  const armL=makeArm(-0.31),armR=makeArm(0.31);
  playerGroup.add(armL.pivot,armR.pivot);

  const gunMat=new THREE.MeshStandardMaterial({color:0x1b2026,metalness:0.7,roughness:0.32});
  const woodStockMat=new THREE.MeshStandardMaterial({color:0x5b3a24,roughness:0.78});
  const bladeMat=new THREE.MeshStandardMaterial({color:0xcbd5e1,metalness:0.85,roughness:0.22});

  const pistolGroup=new THREE.Group();
  const pSlide=new THREE.Mesh(new THREE.BoxGeometry(0.05,0.065,0.24),gunMat);pSlide.position.set(0,0.02,0.08);
  const pGrip=new THREE.Mesh(new THREE.BoxGeometry(0.045,0.1,0.06),gunMat);pGrip.position.set(0,-0.04,0);pGrip.rotation.x=0.2;
  pistolGroup.add(pSlide,pGrip);
  armR.hand.add(pistolGroup);

  const rifleGroup=new THREE.Group();
  const rBarrel=new THREE.Mesh(new THREE.BoxGeometry(0.045,0.055,0.66),gunMat);rBarrel.position.set(0,0.02,0.24);
  const rStock=new THREE.Mesh(new THREE.BoxGeometry(0.06,0.09,0.34),woodStockMat);rStock.position.set(0,-0.01,-0.16);
  rifleGroup.add(rBarrel,rStock);rifleGroup.visible=false;
  armR.hand.add(rifleGroup);

  const knifeGroup=new THREE.Group();
  const kHilt=new THREE.Mesh(new THREE.BoxGeometry(0.04,0.04,0.11),woodStockMat);kHilt.position.set(0,0,0.03);
  const kBlade=new THREE.Mesh(new THREE.BoxGeometry(0.018,0.042,0.22),bladeMat);kBlade.position.set(0,0,0.19);
  knifeGroup.add(kHilt,kBlade);knifeGroup.visible=false;
  armR.hand.add(knifeGroup);

  const muzzleFlash=new THREE.Mesh(
    new THREE.SphereGeometry(0.13,8,8),
    new THREE.MeshBasicMaterial({color:0xffd166,transparent:true,opacity:0.9})
  );
  muzzleFlash.visible=false;scene.add(muzzleFlash);
  scene.add(playerGroup);

  let infected=[],tracers=[];
  let hp=100,reloading=false,playing=false,roundOver=false,aiming=false,stealth=false,listenMode=false;
  let weaponIdx=0;
  const weapons=[
    {name:"PISTOLA",ammo:12,maxAmmo:12,reserve:36,dmg:45,cd:210,range:48},
    {name:"RIFLE DE CAÇA",ammo:5,maxAmmo:5,reserve:15,dmg:95,cd:520,range:65},
    {name:"FACA (CORPO A CORPO)",ammo:99,maxAmmo:99,reserve:99,dmg:50,cd:340,range:2.7}
  ];
  let px=0,pz=44,py=0,yaw=0,pitch=0.14,walkPhase=0,lastShot=0,meleeSwing=0,flashTimer=0;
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
    pistolGroup.visible=(weaponIdx===0);
    rifleGroup.visible=(weaponIdx===1);
    knifeGroup.visible=(weaponIdx===2);
  }

  function selectWeapon(idx){
    if(idx<0||idx>2||idx===weaponIdx)return;
    weaponIdx=idx;reloading=false;syncWeaponUI();
  }

  // Infectados com visual fúngico detalhado de TLOU (Clicker com rosto fendido e pústulas)
  function createInfected(kind,x,z){
    const isClicker=kind==="clicker";
    const g=new THREE.Group();
    const skinMat=new THREE.MeshStandardMaterial({color:isClicker?0x6c6258:0x786c5e,roughness:0.86,emissive:0x000000});
    const tornMat=new THREE.MeshStandardMaterial({color:isClicker?0x362b25:0x343a32,roughness:0.92,emissive:0x000000});

    const torso=new THREE.Mesh(new THREE.BoxGeometry(0.68,0.92,0.38),tornMat);
    torso.position.set(0,1.22,0.06);torso.rotation.x=isClicker?0.22:0.32;torso.castShadow=true;

    const headPivot=new THREE.Group();
    headPivot.position.set(0,1.88,0.2);
    
    const lowerHead=new THREE.Mesh(new THREE.BoxGeometry(0.36,0.22,0.36),skinMat);
    lowerHead.position.y=-0.08;lowerHead.castShadow=true;headPivot.add(lowerHead);

    const mats=[skinMat,tornMat];

    if(isClicker){
      const fungMat1=new THREE.MeshStandardMaterial({color:0x965c34,roughness:0.75,emissive:0x1a0800});
      const fungMat2=new THREE.MeshStandardMaterial({color:0xd9822b,roughness:0.68,emissive:0x220c00});
      const darkSporeMat=new THREE.MeshStandardMaterial({color:0x543219,roughness:0.85});
      mats.push(fungMat1,fungMat2,darkSporeMat);

      // Crânio partido ao meio em leque central fúngico
      const fPlateL=new THREE.Mesh(new THREE.BoxGeometry(0.24,0.38,0.32),fungMat1);
      fPlateL.position.set(-0.16,0.16,0.05);fPlateL.rotation.z=0.32;fPlateL.rotation.y=-0.15;fPlateL.castShadow=true;
      headPivot.add(fPlateL);

      const fPlateR=new THREE.Mesh(new THREE.BoxGeometry(0.24,0.38,0.32),fungMat1);
      fPlateR.position.set(0.16,0.16,0.05);fPlateR.rotation.z=-0.32;fPlateR.rotation.y=0.15;fPlateR.castShadow=true;
      headPivot.add(fPlateR);

      // Pústulas fúngicas e coroa de fungo superior
      const crest=new THREE.Mesh(new THREE.DodecahedronGeometry(0.24,0),fungMat2);
      crest.position.set(0,0.34,0.02);crest.castShadow=true;headPivot.add(crest);

      const sporeL=new THREE.Mesh(new THREE.SphereGeometry(0.13,6,6),darkSporeMat);
      sporeL.position.set(-0.12,0.26,0.18);headPivot.add(sporeL);
      const sporeR=new THREE.Mesh(new THREE.SphereGeometry(0.13,6,6),darkSporeMat);
      sporeR.position.set(0.12,0.26,0.18);headPivot.add(sporeR);

      // Crescimento fúngico nos ombros
      const shoulderFungL=new THREE.Mesh(new THREE.DodecahedronGeometry(0.18,0),fungMat1);
      shoulderFungL.position.set(-0.35,1.52,0.1);torso.add(shoulderFungL);
      const shoulderFungR=new THREE.Mesh(new THREE.DodecahedronGeometry(0.18,0),fungMat1);
      shoulderFungR.position.set(0.35,1.52,0.1);torso.add(shoulderFungR);
    } else {
      // Runner: cabeça humana deformada com pústulas menores na testa
      const rHead=new THREE.Mesh(new THREE.SphereGeometry(0.18,10,10),skinMat);
      rHead.position.set(0,0.1,0);rHead.castShadow=true;headPivot.add(rHead);
      const infectionMark=new THREE.Mesh(new THREE.BoxGeometry(0.14,0.12,0.16),new THREE.MeshStandardMaterial({color:0x6b3a24}));
      infectionMark.position.set(0,0.18,0.12);headPivot.add(infectionMark);
    }

    g.add(torso,headPivot);

    const legL=new THREE.Mesh(new THREE.BoxGeometry(0.22,0.78,0.24),tornMat);legL.position.set(-0.18,0.39,0);
    const legR=new THREE.Mesh(new THREE.BoxGeometry(0.22,0.78,0.24),tornMat);legR.position.set(0.18,0.39,0);
    const armL=new THREE.Mesh(new THREE.BoxGeometry(0.17,0.68,0.17),skinMat);armL.position.set(-0.42,1.24,0.34);armL.rotation.x=-0.65;
    const armR=new THREE.Mesh(new THREE.BoxGeometry(0.17,0.68,0.17),skinMat);armR.position.set(0.42,1.24,0.34);armR.rotation.x=-0.65;
    g.add(legL,legR,armL,armR);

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
      showBanner("CIDADE LIMPA — Nova Ondada...",1400);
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
    px=0;pz=44;py=0;yaw=0;pitch=0.14;
    const spawns=[
      ["runner",-18,-20],["runner",18,-20],["runner",-34,-12],["runner",34,-14],["runner",0,-34],
      ["clicker",8,-28],["clicker",-18,20],["clicker",18,20],["clicker",54,-20]
    ];
    spawns.forEach(s=>infected.push(createInfected(s[0],s[1],s[2])));
    updateInfectedCount();
    if(msg)showBanner(msg,1200);
  }

  function canOccupy(x,z,r=0.45){
    for(let i=0;i<colliders.length;i++){
      const b=colliders[i];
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
    const geo=new THREE.BufferGeometry().setFromPoints([startPos.clone(),endPos.clone()]);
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

    if(w.ammo<=0){reload();return;}
    lastShot=now;w.ammo--;syncWeaponUI();
    if(w.ammo===0)reload();

    sfx(weaponIdx===1?135:210,weaponIdx===1?0.18:0.11,"sawtooth",0.24);
    infected.forEach(inf=>{
      if(inf.alive&&Math.hypot(inf.x-px,inf.z-pz)<46)inf.alerted=true;
    });

    const muzzleWorld=new THREE.Vector3();
    if(weaponIdx===1)rBarrel.getWorldPosition(muzzleWorld);
    else pSlide.getWorldPosition(muzzleWorld);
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
    lastMX=null;lastMY=null;resetEncounter("CIDADE DE SEATTLE — EXPLORAÇÃO ATIVA");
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
      const speed=stealth?3.5:7.4;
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

      if(meleeSwing>0){
        armR.pivot.rotation.x=-1.65+meleeSwing*1.15;
        armR.pivot.rotation.y=-0.35;
        armL.pivot.rotation.x=-0.5;
      }else if(weaponIdx===1){
        armR.pivot.rotation.x=-1.35;
        armR.pivot.rotation.y=-0.15;
        armL.pivot.rotation.x=-1.28;
        armL.pivot.rotation.y=0.42;
      }else{
        armR.pivot.rotation.x=aiming?-1.45:-1.25+Math.sin(walkPhase)*0.08;
        armR.pivot.rotation.y=-0.08;
        armL.pivot.rotation.x=-0.22-Math.sin(walkPhase)*0.22;
        armL.pivot.rotation.y=0;
      }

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

      scene.background.setHex(listenMode?0x111f1b:0x25332e);
      infected.forEach(inf=>{
        if(!inf.alive)return;
        const dx=px-inf.x,dz=pz-inf.z;
        const dist=Math.hypot(dx,dz)||1;
        const detectRange=stealth?5.2:16.5;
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
