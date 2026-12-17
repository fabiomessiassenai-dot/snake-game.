import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Subway Surfers 3D | Streamlit", page_icon="🏃", layout="wide")
st.markdown("<style>.block-container{padding:0.5rem 1rem;max-width:1200px;}#MainMenu,footer,header{visibility:hidden;}.stApp{background:#0b1020;}</style>", unsafe_allow_html=True)

game_html = """<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8">
<style>
*{box-sizing:border-box;margin:0;padding:0;font-family:Arial,sans-serif;user-select:none}
html,body{overflow:hidden;background:#0b1020;width:100%;height:620px;position:relative;touch-action:none}
canvas{display:block;width:100%;height:100%}
#err{position:fixed;top:0;left:0;right:0;background:#b91c1c;color:#fff;padding:8px;font-size:13px;z-index:99;display:none}
#hud{position:fixed;inset:0;pointer-events:none;z-index:10;display:none;color:#fff;font-weight:900;text-shadow:0 2px 6px rgba(0,0,0,.75)}
.topBar{position:absolute;top:14px;left:18px;right:18px;display:flex;justify-content:space-between;align-items:flex-start}
.box{background:rgba(15,23,42,.72);border:2px solid rgba(255,255,255,.18);border-radius:12px;padding:10px 16px}
.scoreBig{font-size:26px;color:#fff}
.subStat{font-size:14px;color:#fde047;margin-top:2px}
#boardStatus{position:fixed;bottom:18px;left:50%;transform:translateX(-50%);background:rgba(14,165,233,.88);color:#fff;padding:8px 18px;border-radius:999px;font-size:14px;display:none;pointer-events:none;z-index:12}
#overlay{position:fixed;inset:0;background:rgba(10,16,32,.84);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:14px;color:#fff;z-index:20;text-align:center;padding:16px}
#overlay h1{font-size:40px;color:#38bdf8;letter-spacing:1px}
#overlay p{color:#e2e8f0;font-size:15px;line-height:1.55;max-width:640px}
#btn{background:#facc15;color:#111827;border:none;padding:14px 44px;font-size:21px;font-weight:900;border-radius:10px;cursor:pointer;box-shadow:0 6px 20px rgba(250,204,21,.35)}
#btn:hover{background:#fde047}
</style>
</head>
<body>
<div id="err"></div>
<div id="overlay">
  <h1>SUBWAY SURFERS 3D</h1>
  <p><b>A / D</b> ou <b>← / →</b>: Trocar de trilho &nbsp;|&nbsp; <b>W / ↑ / Espaço</b>: Pular &nbsp;|&nbsp; <b>S / ↓</b>: Rolar &nbsp;|&nbsp; <b>H</b> ou <b>2x Clique</b>: Hoverboard</p>
  <button id="btn" type="button">JOGAR</button>
</div>
<div id="boardStatus">HOVERBOARD ATIVO</div>
<div id="hud">
  <div class="topBar">
    <div class="box">
      <div class="scoreBig"><span id="score">0</span> m</div>
      <div class="subStat">RECORD: <span id="best">0</span> m</div>
    </div>
    <div class="box" style="text-align:right">
      <div class="scoreBig" style="color:#facc15">🪙 <span id="coins">0</span></div>
      <div class="subStat" style="color:#38bdf8">BOARDS: <span id="boards">2</span></div>
    </div>
  </div>
</div>

<script>
window.onerror=function(msg,url,line){
  const e=document.getElementById("err");e.style.display="block";e.textContent="ERRO JS: "+msg+" (linha "+line+")";
};
</script>
<script src="https://unpkg.com/three@0.128.0/build/three.min.js"></script>
<script>
(function(){
  if(typeof THREE==="undefined"){
    const e=document.getElementById("err");e.style.display="block";e.textContent="ERRO: Three.js não carregou.";return;
  }

  const ov=document.getElementById("overlay"),btn=document.getElementById("btn"),hud=document.getElementById("hud");
  const scoreEl=document.getElementById("score"),bestEl=document.getElementById("best"),coinsEl=document.getElementById("coins"),boardsEl=document.getElementById("boards"),bStatus=document.getElementById("boardStatus");

  const LANES=[-3.2,0,3.2];
  let bestDist=Number(localStorage.getItem("ss3d_best"))||0;
  bestEl.textContent=bestDist;

  const scene=new THREE.Scene();
  scene.background=new THREE.Color(0x60a5fa);
  scene.fog=new THREE.Fog(0x93c5fd,28,115);

  const w=window.innerWidth||900,h=window.innerHeight||600;
  const camera=new THREE.PerspectiveCamera(68,w/h,0.1,160);
  camera.position.set(0,4.8,8.5);
  camera.lookAt(0,1.6,-12);

  const renderer=new THREE.WebGLRenderer({antialias:true});
  renderer.setSize(w,h);
  renderer.shadowMap.enabled=true;
  document.body.appendChild(renderer.domElement);

  scene.add(new THREE.HemisphereLight(0xffffff,0x475569,0.95));
  const sun=new THREE.DirectionalLight(0xfffbeb,0.9);
  sun.position.set(16,28,14);sun.castShadow=true;scene.add(sun);

  // Chão e trilhos
  const ground=new THREE.Mesh(new THREE.PlaneGeometry(24,220),new THREE.MeshStandardMaterial({color:0x334155,roughness:0.9}));
  ground.rotation.x=-Math.PI/2;ground.position.z=-70;ground.receiveShadow=true;scene.add(ground);

  const railMat=new THREE.MeshStandardMaterial({color:0x94a3b8,metalness:0.8,roughness:0.3});
  const sleeperMat=new THREE.MeshStandardMaterial({color:0x5c3a21,roughness:0.95});
  const sleepers=[];
  for(let z=12;z>-140;z-=2.2){
    const sl=new THREE.Mesh(new THREE.BoxGeometry(10.5,0.14,0.45),sleeperMat);
    sl.position.set(0,0.06,z);scene.add(sl);sleepers.push(sl);
  }
  LANES.forEach(lx=>{
    [-0.75,0.75].forEach(off=>{
      const r=new THREE.Mesh(new THREE.BoxGeometry(0.14,0.18,160),railMat);
      r.position.set(lx+off,0.16,-60);scene.add(r);
    });
  });

  // Personagem corredor + hoverboard
  const player=new THREE.Group();
  const bodyMesh=new THREE.Mesh(new THREE.BoxGeometry(0.9,1.3,0.55),new THREE.MeshStandardMaterial({color:0xef4444}));
  bodyMesh.position.y=1.25;bodyMesh.castShadow=true;
  const headMesh=new THREE.Mesh(new THREE.BoxGeometry(0.62,0.62,0.62),new THREE.MeshStandardMaterial({color:0xfbbf24}));
  headMesh.position.y=2.25;headMesh.castShadow=true;
  const capMesh=new THREE.Mesh(new THREE.BoxGeometry(0.66,0.22,0.72),new THREE.MeshStandardMaterial({color:0x2563eb}));
  capMesh.position.set(0,2.54,-0.04);
  const boardMesh=new THREE.Mesh(new THREE.BoxGeometry(1.15,0.16,2.1),new THREE.MeshStandardMaterial({color:0x0ea5e9,emissive:0x0284c7,emissiveIntensity:0.4}));
  boardMesh.position.set(0,0.22,0);boardMesh.visible=false;
  player.add(bodyMesh,headMesh,capMesh,boardMesh);
  scene.add(player);

  const AudioCtx=window.AudioContext||window.webkitAudioContext;let actx=null;
  function beep(freq,dur,type="sine",vol=0.14){
    try{
      if(!actx)actx=new AudioCtx();if(actx.state==="suspended")actx.resume();
      const n=actx.currentTime,o=actx.createOscillator(),g=actx.createGain();
      o.type=type;o.frequency.setValueAtTime(freq,n);
      g.gain.setValueAtTime(vol,n);g.gain.exponentialRampToValueAtTime(0.008,n+dur);
      o.connect(g);g.connect(actx.destination);o.start(n);o.stop(n+dur);
    }catch(e){}
  }

  let obstacles=[],coinItems=[],playing=false,lane=1,vy=0,onGround=true,rolling=false,rollTimer=0;
  let dist=0,coins=0,boards=2,boardActive=false,boardTimer=0,speed=22,spawnTimer=0,runCycle=0;

  function clearEntities(){
    obstacles.forEach(o=>scene.remove(o.mesh));obstacles=[];
    coinItems.forEach(c=>scene.remove(c.mesh));coinItems=[];
  }

  function spawnRow(){
    const z=-105;
    const rLane=Math.floor(Math.random()*3);
    const kind=Math.random();
    if(kind<0.45){
      // Trem
      const train=new THREE.Group();
      const col=Math.random()>0.5?0xdc2626:0x16a34a;
      const hull=new THREE.Mesh(new THREE.BoxGeometry(2.35,3.2,13),new THREE.MeshStandardMaterial({color:col,roughness:0.4}));
      hull.position.y=1.75;hull.castShadow=true;
      const stripe=new THREE.Mesh(new THREE.BoxGeometry(2.4,0.45,13.05),new THREE.MeshStandardMaterial({color:0xf8fafc}));
      stripe.position.y=2.3;
      const light=new THREE.Mesh(new THREE.SphereGeometry(0.22,8,8),new THREE.MeshBasicMaterial({color:0xfef08a}));
      light.position.set(0,1.1,6.55);
      train.add(hull,stripe,light);train.position.set(LANES[rLane],0,z);
      scene.add(train);
      obstacles.push({mesh:train,lane:rLane,z,halfLen:6.5,topY:3.35,type:"train"});
    }else if(kind<0.8){
      // Barreira baixa
      const bar=new THREE.Mesh(new THREE.BoxGeometry(2.2,1.15,0.6),new THREE.MeshStandardMaterial({color:0xf97316}));
      bar.position.set(LANES[rLane],0.65,z);bar.castShadow=true;scene.add(bar);
      obstacles.push({mesh:bar,lane:rLane,z,halfLen:0.4,topY:1.25,type:"low"});
    }else{
      // Barreira alta (precisa rolar)
      const high=new THREE.Mesh(new THREE.BoxGeometry(2.2,1.3,0.6),new THREE.MeshStandardMaterial({color:0xe11d48}));
      high.position.set(LANES[rLane],2.15,z);high.castShadow=true;scene.add(high);
      obstacles.push({mesh:high,lane:rLane,z,halfLen:0.4,topY:99,minY:1.45,type:"high"});
    }

    // Linha de moedas
    const cLane=(rLane+(Math.random()>0.5?1:2))%3;
    for(let i=0;i<4;i++){
      const cm=new THREE.Mesh(new THREE.CylinderGeometry(0.42,0.42,0.12,12),new THREE.MeshStandardMaterial({color:0xfacc15,emissive:0xca8a04,emissiveIntensity:0.35}));
      cm.rotation.z=Math.PI/2;
      cm.position.set(LANES[cLane],1.1,z-i*2.4);
      scene.add(cm);
      coinItems.push({mesh:cm,lane:cLane,z:z-i*2.4,taken:false});
    }
  }

  function activateBoard(){
    if(!playing||boardActive||boards<=0)return;
    boards--;boardsEl.textContent=boards;
    boardActive=true;boardTimer=7.5;
    boardMesh.visible=true;
    bStatus.style.display="block";
    beep(660,0.14,"triangle",0.18);
  }

  function gameOver(){
    playing=false;
    const finalM=Math.floor(dist);
    if(finalM>bestDist){bestDist=finalM;localStorage.setItem("ss3d_best",bestDist);bestEl.textContent=bestDist;}
    beep(160,0.3,"sawtooth",0.22);
    ov.querySelector("h1").textContent="FIM DE JOGO";
    ov.querySelector("p").innerHTML="Você correu <b>"+finalM+" m</b> e pegou <b>"+coins+" moedas</b>.<br><b>A / D</b> ou <b>← / →</b>: Trilhos &nbsp;|&nbsp; <b>W / ↑</b>: Pular &nbsp;|&nbsp; <b>S / ↓</b>: Rolar";
    btn.textContent="JOGAR NOVAMENTE";
    ov.style.display="flex";hud.style.display="none";bStatus.style.display="none";
  }

  function startGame(){
    clearEntities();
    lane=1;vy=0;onGround=true;rolling=false;rollTimer=0;
    dist=0;coins=0;boards=2;boardActive=false;boardTimer=0;speed=22;spawnTimer=0.2;
    player.position.set(LANES[1],0,4);player.scale.set(1,1,1);boardMesh.visible=false;
    scoreEl.textContent="0";coinsEl.textContent="0";boardsEl.textContent="2";
    bStatus.style.display="none";ov.style.display="none";hud.style.display="block";
    playing=true;window.focus();
  }

  function moveLane(d){
    if(!playing)return;
    lane=Math.max(0,Math.min(2,lane+d));
    beep(340,0.05,"sine",0.08);
  }
  function jump(){
    if(!playing||!onGround)return;
    vy=11.5;onGround=false;rolling=false;player.scale.y=1;
    beep(520,0.09,"sine",0.12);
  }
  function roll(){
    if(!playing)return;
    if(!onGround)vy=-14;
    rolling=true;rollTimer=0.65;player.scale.y=0.52;
    beep(250,0.08,"triangle",0.1);
  }

  btn.addEventListener("click",startGame);
  document.addEventListener("dblclick",activateBoard);
  document.addEventListener("keydown",e=>{
    const k=e.key.toLowerCase();
    if(["arrowleft","arrowright","arrowup","arrowdown"," "].includes(k))e.preventDefault();
    if(k==="a"||k==="arrowleft")moveLane(-1);
    else if(k==="d"||k==="arrowright")moveLane(1);
    else if(k==="w"||k==="arrowup"||k===" ")jump();
    else if(k==="s"||k==="arrowdown")roll();
    else if(k==="h")activateBoard();
  });

  let sx=0,sy=0;
  document.addEventListener("touchstart",e=>{if(e.touches[0]){sx=e.touches[0].clientX;sy=e.touches[0].clientY;}},{passive:true});
  document.addEventListener("touchend",e=>{
    if(!e.changedTouches[0]||!playing)return;
    const dx=e.changedTouches[0].clientX-sx,dy=e.changedTouches[0].clientY-sy;
    if(Math.abs(dx)>28||Math.abs(dy)>28){
      if(Math.abs(dx)>Math.abs(dy))moveLane(dx>0?1:-1);
      else if(dy<0)jump();else roll();
    }
  },{passive:true});

  window.addEventListener("resize",()=>{
    const nw=window.innerWidth||900,nh=window.innerHeight||600;
    camera.aspect=nw/nh;camera.updateProjectionMatrix();renderer.setSize(nw,nh);
  });

  let prev=performance.now();
  function animate(now){
    requestAnimationFrame(animate);
    const dt=Math.min((now-prev)/1000,0.05);prev=now;

    if(playing){
      speed=Math.min(44,22+dist*0.025);
      dist+=speed*dt;
      scoreEl.textContent=Math.floor(dist);

      sleepers.forEach(sl=>{sl.position.z+=speed*dt;if(sl.position.z>14)sl.position.z-=154;});

      if(boardActive){
        boardTimer-=dt;
        bStatus.textContent="HOVERBOARD ATIVO ("+boardTimer.toFixed(1)+"s)";
        if(boardTimer<=0){boardActive=false;boardMesh.visible=false;bStatus.style.display="none";}
      }

      // Movimento lateral suave e física vertical
      player.position.x+=(LANES[lane]-player.position.x)*Math.min(1,dt*16);
      vy-=29*dt;
      player.position.y+=vy*dt;

      // Checa pouso em cima de trem ou chão
      let groundY=0;
      obstacles.forEach(o=>{
        if(o.type==="train"&&Math.abs(player.position.x-LANES[o.lane])<1.1&&Math.abs(player.position.z-o.z)<o.halfLen){
          if(player.position.y>=o.topY-0.45&&vy<=0)groundY=Math.max(groundY,o.topY);
        }
      });
      if(player.position.y<=groundY){player.position.y=groundY;vy=0;onGround=true;}
      else onGround=false;

      if(rolling){
        rollTimer-=dt;
        if(rollTimer<=0){rolling=false;player.scale.y=1;}
      }

      runCycle+=dt*speed*0.7;
      bodyMesh.rotation.z=Math.sin(runCycle)*0.05;

      spawnTimer-=dt;
      if(spawnTimer<=0){spawnRow();spawnTimer=Math.max(0.65,1.35-(speed-22)*0.02);}

      // Moedas
      coinItems.forEach(c=>{
        c.z+=speed*dt;c.mesh.position.z=c.z;c.mesh.rotation.y+=dt*4;
        if(!c.taken&&Math.abs(player.position.x-LANES[c.lane])<1.1&&Math.abs(c.z-player.position.z)<1.2&&Math.abs(player.position.y+1-1.1)<1.5){
          c.taken=true;scene.remove(c.mesh);coins++;coinsEl.textContent=coins;beep(880,0.07,"sine",0.13);
        }
        if(c.z>14){c.taken=true;scene.remove(c.mesh);}
      });
      coinItems=coinItems.filter(c=>!c.taken);

      // Colisão com obstáculos
      const pBottom=player.position.y;
      const pTop=player.position.y+(rolling?1.1:2.2);
      for(let i=obstacles.length-1;i>=0;i--){
        const o=obstacles[i];
        o.z+=speed*dt;o.mesh.position.z=o.z;
        if(Math.abs(player.position.x-LANES[o.lane])<1.05&&Math.abs(o.z-player.position.z)<o.halfLen){
          let hit=false;
          if(o.type==="train")hit=(pBottom<o.topY-0.45);
          else if(o.type==="low")hit=(pBottom<o.topY-0.1);
          else if(o.type==="high")hit=(pTop>o.minY+0.1);
          if(hit){
            if(boardActive){
              boardActive=false;boardMesh.visible=false;bStatus.style.display="none";
              scene.remove(o.mesh);obstacles.splice(i,1);
              beep(440,0.16,"square",0.15);
              continue;
            }else{
              gameOver();return;
            }
          }
        }
        if(o.z>16){scene.remove(o.mesh);obstacles.splice(i,1);}
      }
    }

    renderer.render(scene,camera);
  }
  animate(performance.now());
})();
</script>
</body>
</html>"""

components.html(game_html, height=640)
