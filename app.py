import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="TLOU Part II — Protótipo 3D", page_icon="🌿", layout="wide")
st.markdown(
    "<style>.block-container{padding:0!important;margin:0!important;max-width:100%!important;}#MainMenu,footer,header,[data-testid='stToolbar'],[data-testid='stDecoration'],[data-testid='stStatusWidget']{display:none!important;visibility:hidden!important;}.stApp{background:#0b0f14;overflow:hidden;}</style>",
    unsafe_allow_html=True,
)

game_html = """<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8">
<style>
*{box-sizing:border-box;margin:0;padding:0;font-family:Arial,sans-serif;user-select:none}
html,body{overflow:hidden;background:#0b0f14;width:100vw;height:100vh;position:fixed;inset:0}
#gameRoot{position:relative;width:100vw;height:100vh;overflow:hidden;background:#0b0f14}
canvas{display:block;width:100%;height:100%;cursor:crosshair}
#err{position:fixed;top:0;left:0;right:0;background:#991b1b;color:#fff;padding:8px;font-size:13px;z-index:99;display:none}
#hud{position:fixed;inset:0;pointer-events:none;z-index:5;display:none;color:#f1f5f9;font-weight:bold;text-shadow:1px 1px 4px #000}
#topBar{position:absolute;top:14px;left:50%;transform:translateX(-50%);background:rgba(12,17,23,.82);border:1px solid rgba(148,163,184,.25);padding:8px 20px;border-radius:6px;font-size:15px;display:flex;gap:18px}
#listenTag{position:absolute;top:56px;left:50%;transform:translateX(-50%);background:rgba(217,119,6,.88);color:#090d16;padding:4px 14px;border-radius:999px;font-size:12px;display:none}
#fsBtn{position:fixed;top:14px;right:18px;pointer-events:auto;background:rgba(15,23,42,.86);color:#f8fafc;border:1px solid rgba(255,255,255,.22);padding:8px 14px;border-radius:6px;font-size:12px;cursor:pointer;z-index:16}
#fsBtn:hover{border-color:#f59e0b;color:#fde68a}
#botLeft{position:absolute;bottom:16px;left:20px;background:rgba(12,17,23,.82);border-left:4px solid #22c55e;padding:10px 16px;border-radius:4px;font-size:20px}
#botRight{position:absolute;bottom:16px;right:20px;background:rgba(12,17,23,.82);border-right:4px solid #f59e0b;padding:10px 16px;border-radius:4px;font-size:20px}
#controlsTip{position:absolute;bottom:16px;left:50%;transform:translateX(-50%);background:rgba(12,17,23,.82);border:1px solid rgba(255,255,255,.14);padding:7px 16px;border-radius:6px;font-size:12px;color:#cbd5e1;white-space:nowrap}
#reticle{position:fixed;top:50%;left:50%;transform:translate(-50%,-50%);width:14px;height:14px;border:1.5px solid rgba(248,250,252,.85);border-radius:50%;pointer-events:none;z-index:10;display:none}
#banner{position:fixed;top:36%;left:50%;transform:translate(-50%,-50%);background:rgba(11,15,20,.9);border:1px solid rgba(245,158,11,.5);color:#fde68a;padding:14px 32px;border-radius:8px;font-size:24px;font-weight:900;pointer-events:none;z-index:15;display:none;text-align:center}
#overlay{position:fixed;inset:0;background:rgba(11,15,20,.9);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:14px;color:#f8fafc;z-index:20;text-align:center;padding:18px}
#overlay h1{font-size:34px;color:#e2e8f0;letter-spacing:1.5px}
#overlay p{color:#94a3b8;font-size:14px;line-height:1.65;max-width:740px}
#btn{background:#f59e0b;color:#090d16;border:none;padding:13px 40px;font-size:18px;font-weight:900;border-radius:6px;cursor:pointer}
#btn:hover{background:#fbbf24}
</style>
</head>
<body>
<div id="gameRoot">
<div id="err"></div>
<div id="banner"></div>
<button id="fsBtn" type="button">TELA CHEIA [F]</button>
<div id="overlay">
  <h1>SEATTLE OVERGROWN — PROTÓTIPO 3D</h1>
  <p>Recriação jogável inspirada em <i>The Last of Us Part II</i> com Runners, Clickers, furtividade e Modo Escuta.<br>
  <b>WASD</b>: Mover &nbsp;|&nbsp; <b>Mouse / Setas ← →</b>: Câmera &nbsp;|&nbsp; <b>C / Ctrl</b>: Furtivo &nbsp;|&nbsp; <b>Q</b>: Modo Escuta<br>
  <b>Botão Direito / X</b>: Mirar &nbsp;|&nbsp; <b>Clique / Espaço</b>: Atirar &nbsp;|&nbsp; <b>R</b>: Recarregar &nbsp;|&nbsp; <b>F</b>: Tela Cheia</p>
  <button id="btn" type="button">INICIAR JORNADA</button>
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
  const hpVal=document.getElementById("hpVal"),ammoVal=document.getElementById("ammoVal"),resVal=document.getElementById("resVal"),banner=document.getElementById("banner");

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

  function makeGroundTex(){
    const c=document.createElement("canvas");c.width=256;c.height=256;const x=c.getContext("2d");
    x.fillStyle="#242c26";x.fillRect(0,0,256,256);
    for(let i=0;i<2200;i++){
      x.fillStyle=Math.random()<0.45?"rgba(58,82,52,0.28)":"rgba(20,24,22,0.25)";
      x.fillRect(Math.random()*256,Math.random()*256,3,3);
    }
    x.strokeStyle="rgba(15,20,18,0.45)";x.lineWidth=2;
    for(let i=0;i<16;i++){x.beginPath();x.moveTo(Math.random()*256,0);x.lineTo(Math.random()*256,256);x.stroke();}
    const t=new THREE.CanvasTexture(c);t.wrapS=t.wrapT=THREE.RepeatWrapping;t.repeat.set(22,22);return t;
  }

  function makeConcreteTex(){
    const c=document.createElement("canvas");c.width=256;c.height=256;const x=c.getContext("2d");
    x.fillStyle="#3b4248";x.fillRect(0,0,256,256);
    x.fillStyle="rgba(47,76,45,0.35)";x.fillRect(0,185,256,71);
    for(let i=0;i<1500;i++){x.fillStyle="rgba(255,255,255,0.03)";x.fillRect(Math.random()*256,Math.random()*256,2,2);}
    const t=new THREE.CanvasTexture(c);t.wrapS=t.wrapT=THREE.RepeatWrapping;t.repeat.set(2,2);return t;
  }

  const scene=new THREE.Scene();
  scene.background=new THREE.Color(0x16201e);
  scene.fog=new THREE.FogExp2(0x192421,0.014);

  const {vw,vh}=getViewportSize();
  const camera=new THREE.PerspectiveCamera(65,vw/vh,0.1,160);
  const renderer=new THREE.WebGLRenderer({antialias:true});
  renderer.setSize(vw,vh);
  renderer.shadowMap.enabled=true;
  renderer.shadowMap.type=THREE.PCFSoftShadowMap;
  root.appendChild(renderer.domElement);

  const hemi=new THREE.HemisphereLight(0x9fb3a6,0x141917,0.85);
  scene.add(hemi);
  const sun=new THREE.DirectionalLight(0xdbe7d8,1.15);
  sun.position.set(22,36,18);sun.castShadow=true;
  sun.shadow.mapSize.width=1024;sun.shadow.mapSize.height=1024;
  sun.shadow.camera.left=-45;sun.shadow.camera.right=45;
  sun.shadow.camera.top=45;sun.shadow.camera.bottom=-45;
  scene.add(sun);

  const ground=new THREE.Mesh(new THREE.PlaneGeometry(88,88),new THREE.MeshStandardMaterial({map:makeGroundTex(),roughness:0.92}));
  ground.rotation.x=-Math.PI/2;ground.receiveShadow=true;scene.add(ground);

  const ruinMat=new THREE.MeshStandardMaterial({map:makeConcreteTex(),roughness:0.86});
  const mossMat=new THREE.MeshStandardMaterial({color:0x365334,roughness:0.9});
  const boxes=[];
  function addCover(x,y,z,bw,bh,bd,mat=ruinMat){
    const m=new THREE.Mesh(new THREE.BoxGeometry(bw,bh,bd),mat);
    m.position.set(x,y,z);m.castShadow=true;m.receiveShadow=true;scene.add(m);
    boxes.push({minX:x-bw/2,maxX:x+bw/2,minZ:z-bd/2,maxZ:z+bd/2,topY:y+bh/2});
  }

  addCover(0,4,-44,88,8,2);addCover(0,4,44,88,8,2);
  addCover(-44,4,0,2,8,88);addCover(44,4,0,2,8,88);
  addCover(-14,2.8,-6,2.4,5.6,16);addCover(15,2.8,6,2.4,5.6,16);
  addCover(-6,0.65,12,4.2,1.3,1.6,mossMat);addCover(8,0.75,-14,4.6,1.5,1.8,mossMat);
  addCover(-24,0.7,16,5.0,1.4,1.6,mossMat);addCover(24,0.7,-18,5.0,1.4,1.6,mossMat);

  // Personagem em 3ª pessoa (inspirado em silhueta de sobrevivente)
  const playerGroup=new THREE.Group();
  const jacket=new THREE.Mesh(new THREE.BoxGeometry(0.66,0.92,0.38),new THREE.MeshStandardMaterial({color:0x3b5249,roughness:0.85}));
  jacket.position.y=1.28;jacket.castShadow=true;
  const pHead=new THREE.Mesh(new THREE.BoxGeometry(0.36,0.38,0.36),new THREE.MeshStandardMaterial({color:0xd8b49c,roughness:0.7}));
  pHead.position.y=1.96;pHead.castShadow=true;
  const pLegL=new THREE.Mesh(new THREE.BoxGeometry(0.24,0.8,0.28),new THREE.MeshStandardMaterial({color:0x1f2933,roughness:0.9}));
  pLegL.position.set(-0.17,0.4,0);
  const pLegR=new THREE.Mesh(new THREE.BoxGeometry(0.24,0.8,0.28),new THREE.MeshStandardMaterial({color:0x1f2933,roughness:0.9}));
  pLegR.position.set(0.17,0.4,0);
  const pGun=new THREE.Mesh(new THREE.BoxGeometry(0.08,0.1,0.52),new THREE.MeshStandardMaterial({color:0x111827,metalness:0.65,roughness:0.35}));
  pGun.position.set(0.34,1.32,0.34);
  playerGroup.add(jacket,pHead,pLegL,pLegR,pGun);
  scene.add(playerGroup);

  let infected=[],tracers=[];
  let hp=100,ammo=12,reserve=36,reloading=false,playing=false,roundOver=false,aiming=false,stealth=false,listenMode=false;
  let px=0,pz=28,py=0,vy=0,onGround=true,yaw=0,pitch=0.14,walkPhase=0,lastShot=0;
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

  function createInfected(kind,x,z){
    const isClicker=kind==="clicker";
    const g=new THREE.Group();
    const skinMat=new THREE.MeshStandardMaterial({color:isClicker?0x5c534c:0x6b6257,roughness:0.88,emissive:0x000000});
    const ragMat=new THREE.MeshStandardMaterial({color:isClicker?0x362d27:0x2b332e,roughness:0.92,emissive:0x000000});
    const torso=new THREE.Mesh(new THREE.BoxGeometry(0.7,0.95,0.4),ragMat);torso.position.y=1.28;torso.castShadow=true;
    const head=new THREE.Mesh(new THREE.BoxGeometry(0.4,0.4,0.4),skinMat);head.position.y=1.98;head.castShadow=true;
    g.add(torso,head);
    if(isClicker){
      const fungusMat=new THREE.MeshStandardMaterial({color:0x8c5a3c,roughness:0.8,emissive:0x000000});
      const cap1=new THREE.Mesh(new THREE.BoxGeometry(0.52,0.26,0.46),fungusMat);cap1.position.set(0,2.22,0.04);
      const cap2=new THREE.Mesh(new THREE.BoxGeometry(0.44,0.22,0.34),fungusMat);cap2.position.set(0.14,2.04,0.16);
      g.add(cap1,cap2);
    }
    g.position.set(x,0,z);scene.add(g);
    return {
      kind,mesh:g,x,z,y:0,vy:0,hp:isClicker?120:65,alive:true,
      alerted:false,dir:Math.random()*Math.PI*2,moveT:0.8,phase:Math.random()*6,atkCd:1.0,
      mats:[skinMat,ragMat]
    };
  }

  function updateInfectedCount(){
    const alive=infected.filter(i=>i.alive).length;
    remCount.textContent=alive;
    if(playing&&!roundOver&&alive===0){
      roundOver=true;
      showBanner("ÁREA LIMPA — Próximo Encontro...",1400);
      setTimeout(()=>resetEncounter(),1400);
    }
  }

  function resetEncounter(msg){
    infected.forEach(i=>scene.remove(i.mesh));infected=[];
    tracers.forEach(t=>scene.remove(t.line));tracers=[];
    hp=100;ammo=12;reserve=36;reloading=false;roundOver=false;aiming=false;stealth=false;
    hpVal.textContent=hp;ammoVal.textContent=ammo;resVal.textContent=reserve;
    px=0;pz=28;py=0;vy=0;onGround=true;yaw=0;pitch=0.14;
    const spawns=[
      ["runner",-18,-22],["runner",18,-24],["runner",-6,-30],
      ["clicker",6,-28],["clicker",-24,4],["clicker",22,-4]
    ];
    spawns.forEach(s=>infected.push(createInfected(s[0],s[1],s[2])));
    updateInfectedCount();
    if(msg)showBanner(msg,1200);
  }

  function canOccupy(x,footY,z,r=0.48){
    for(let i=0;i<boxes.length;i++){
      const b=boxes[i];
      if(x+r>b.minX&&x-r<b.maxX&&z+r>b.minZ&&z-r<b.maxZ){
        if(footY<b.topY-0.1)return false;
      }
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

    // Som do tiro alerta infectados próximos
    infected.forEach(inf=>{
      if(inf.alive&&Math.hypot(inf.x-px,inf.z-pz)<38)inf.alerted=true;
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
    lastMX=null;lastMY=null;resetEncounter("SEATTLE — FURTIVIDADE ATIVA");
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

      if(canOccupy(px+mx,py,pz))px+=mx;
      if(canOccupy(px,py,pz+mz))pz+=mz;

      playerGroup.position.set(px,py,pz);
      playerGroup.rotation.y=yaw;
      playerGroup.scale.y=stealth?0.74:1.0;
      pLegL.rotation.x=Math.sin(walkPhase)*0.5;
      pLegR.rotation.x=-Math.sin(walkPhase)*0.5;

      modeLabel.textContent=aiming?"MIRANDO":(stealth?"FURTIVO":"MOVENDO");
      camera.fov+=( (aiming?46:65) - camera.fov )*Math.min(1,dt*12);
      camera.updateProjectionMatrix();

      const camDist=aiming?2.6:4.8;
      const sideOffset=aiming?0.95:0.55;
      const targetCamX=px - fx*camDist + rx*sideOffset;
      const targetCamY=py + (stealth?1.55:2.25) + Math.sin(pitch)*1.4;
      const targetCamZ=pz - fz*camDist + rz*sideOffset;
      camera.position.lerp(new THREE.Vector3(targetCamX,targetCamY,targetCamZ),Math.min(1,dt*14));
      camera.lookAt(px + fx*8 + rx*sideOffset, py + 1.55 - Math.sin(pitch)*2.2, pz + fz*8 + rz*sideOffset);

      // Destaque do Modo Escuta e IA dos Infectados
      scene.background.setHex(listenMode?0x0f1a18:0x16201e);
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
        if(canOccupy(nx,0,inf.z))inf.x=nx; else inf.dir+=1.3;
        if(canOccupy(inf.x,0,nz))inf.z=nz; else inf.dir+=1.3;

        inf.mesh.position.set(inf.x,0,inf.z);
        inf.mesh.lookAt(inf.x+moveDx,0,inf.z+moveDz);

        inf.atkCd-=dt;
        if(dist<1.55&&inf.atkCd<=0){
          inf.atkCd=1.0;
          hp=Math.max(0,hp-(inf.kind==="clicker"?35:18));
          hpVal.textContent=hp;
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
