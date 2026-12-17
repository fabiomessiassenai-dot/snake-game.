import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="CS 3D 5v5 | Streamlit", page_icon="🎯", layout="wide")
st.markdown("<style>.block-container{padding:0.5rem 1rem;max-width:1200px;}#MainMenu,footer,header{visibility:hidden;}.stApp{background:#111;}</style>", unsafe_allow_html=True)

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
.ch{position:absolute;background:#00ff55;box-shadow:0 0 2px #000}
#ch-t{width:2px;height:10px;left:-1px;top:-14px}
#ch-b{width:2px;height:10px;left:-1px;top:4px}
#ch-l{width:10px;height:2px;top:-1px;left:-14px}
#ch-r{width:10px;height:2px;top:-1px;left:4px}
#hud{position:fixed;inset:0;pointer-events:none;z-index:5;display:none;color:#fff;font-weight:bold;text-shadow:1px 1px 3px #000}
#topHud{position:absolute;top:14px;left:50%;transform:translateX(-50%);background:rgba(0,0,0,.65);padding:8px 22px;border-radius:6px;font-size:18px;display:flex;gap:18px;align-items:center}
.ctCol{color:#38bdf8}.trCol{color:#f87171}
#banner{position:fixed;top:38%;left:50%;transform:translate(-50%,-50%);background:rgba(0,0,0,.78);padding:14px 36px;border-radius:8px;font-size:30px;font-weight:bold;color:#facc15;pointer-events:none;z-index:15;display:none}
#botLeft{position:absolute;bottom:18px;left:22px;background:rgba(0,0,0,.55);padding:10px 18px;border-radius:6px;font-size:24px;color:#4ade80}
#botRight{position:absolute;bottom:18px;right:22px;background:rgba(0,0,0,.55);padding:10px 18px;border-radius:6px;font-size:24px;color:#facc15}
#hitmark{position:fixed;top:50%;left:50%;transform:translate(-50%,-50%);color:#fff;font-size:22px;font-weight:bold;pointer-events:none;opacity:0;z-index:11}
#dmgFlash{position:fixed;inset:0;background:rgba(220,38,38,.35);pointer-events:none;opacity:0;z-index:9;transition:opacity 0.1s}
#overlay{position:fixed;inset:0;background:rgba(10,12,16,.84);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:14px;color:#fff;z-index:20;text-align:center}
#overlay h1{font-size:38px;color:#f59e0b;letter-spacing:2px}
#overlay p{color:#d1d5db;font-size:15px}
#btn{background:#f59e0b;color:#111;border:none;padding:14px 42px;font-size:20px;font-weight:bold;border-radius:6px;cursor:pointer}
#btn:hover{background:#fbbf24}
</style>
</head>
<body>
<div id="err"></div>
<div id="dmgFlash"></div>
<div id="banner"></div>
<div id="overlay">
  <h1>CS 3D — 5v5</h1>
  <p><b>WASD</b>: Mover &nbsp;|&nbsp; <b>Mouse / Setas ← →</b>: Mirar &nbsp;|&nbsp; <b>Clique</b>: Atirar &nbsp;|&nbsp; <b>R</b>: Recarregar &nbsp;|&nbsp; <b>Espaço</b>: Pular</p>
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
  <div id="botLeft">✚ <span id="hp">100</span></div>
  <div id="botRight"><span id="ammo">30</span> / <span id="reserve">90</span></div>
</div>

<script>
window.onerror = function(msg, url, line) {
  const e = document.getElementById("err");
  e.style.display = "block";
  e.textContent = "ERRO JS: " + msg + " (linha " + line + ")";
};
</script>
<script src="https://unpkg.com/three@0.128.0/build/three.min.js"></script>
<script>
(function(){
  if (typeof THREE === "undefined") {
    const e = document.getElementById("err");
    e.style.display = "block";
    e.textContent = "ERRO: Three.js não carregou.";
    return;
  }

  const ov=document.getElementById("overlay"),btn=document.getElementById("btn"),hud=document.getElementById("hud"),ch=document.getElementById("crosshair"),hm=document.getElementById("hitmark");
  const killsEl=document.getElementById("kills"),hpEl=document.getElementById("hp"),ammoEl=document.getElementById("ammo"),resEl=document.getElementById("reserve");
  const ctAliveEl=document.getElementById("ctAlive"),trAliveEl=document.getElementById("trAlive"),roundEl=document.getElementById("roundNum"),banner=document.getElementById("banner"),dmgFlash=document.getElementById("dmgFlash");

  const scene=new THREE.Scene();
  scene.background=new THREE.Color(0x9ec5e5);
  scene.fog=new THREE.Fog(0xd8c39e,25,95);

  const w=window.innerWidth||900, h=window.innerHeight||600;
  const camera=new THREE.PerspectiveCamera(75,w/h,0.1,150);
  const renderer=new THREE.WebGLRenderer({antialias:true});
  renderer.setSize(w,h);
  document.body.appendChild(renderer.domElement);

  scene.add(new THREE.HemisphereLight(0xfff6e0,0x8b7355,1.0));
  const sun=new THREE.DirectionalLight(0xfff0cc,0.8);
  sun.position.set(25,40,20);
  scene.add(sun);

  const floor=new THREE.Mesh(new THREE.PlaneGeometry(80,80),new THREE.MeshStandardMaterial({color:0xd2b48c,roughness:0.95}));
  floor.rotation.x=-Math.PI/2;
  scene.add(floor);

  const wallMat=new THREE.MeshStandardMaterial({color:0xc8a478,roughness:0.9});
  const crateMat=new THREE.MeshStandardMaterial({color:0x8b5a2b,roughness:0.85});
  const colliders=[];
  function addBox(x,y,z,bw,bh,bd,mat){
    const m=new THREE.Mesh(new THREE.BoxGeometry(bw,bh,bd),mat);
    m.position.set(x,y,z);scene.add(m);
    colliders.push({minX:x-bw/2-0.6,maxX:x+bw/2+0.6,minZ:z-bd/2-0.6,maxZ:z+bd/2+0.6});
  }
  addBox(0,3,-40,80,6,2,wallMat);addBox(0,3,40,80,6,2,wallMat);addBox(-40,3,0,2,6,80,wallMat);addBox(40,3,0,2,6,80,wallMat);
  addBox(-10,1.2,-12,2.4,2.4,2.4,crateMat);addBox(-10,3.6,-12,2.2,2.2,2.2,crateMat);addBox(12,1.2,-6,2.8,2.4,2.8,crateMat);
  addBox(0,2.5,-22,12,5,2,wallMat);addBox(-18,2.5,8,2,5,14,wallMat);addBox(18,2.5,10,12,5,2,wallMat);addBox(4,1.2,10,2.4,2.4,2.4,crateMat);addBox(-6,1.2,18,2.6,2.4,2.6,crateMat);

  const gun=new THREE.Group();
  const body=new THREE.Mesh(new THREE.BoxGeometry(0.12,0.16,0.65),new THREE.MeshStandardMaterial({color:0x222222}));
  const stock=new THREE.Mesh(new THREE.BoxGeometry(0.1,0.14,0.3),new THREE.MeshStandardMaterial({color:0x6b3e26}));stock.position.set(0,-0.02,0.42);
  const barrel=new THREE.Mesh(new THREE.BoxGeometry(0.05,0.05,0.35),new THREE.MeshStandardMaterial({color:0x111111}));barrel.position.set(0,0.04,-0.45);
  const flash=new THREE.Mesh(new THREE.SphereGeometry(0.12,6,6),new THREE.MeshBasicMaterial({color:0xffdd33}));flash.position.set(0,0.04,-0.66);flash.visible=false;
  gun.add(body,stock,barrel,flash);gun.position.set(0.32,-0.28,-0.55);camera.add(gun);scene.add(camera);

  let bots=[],tracers=[],kills=0,hp=100,ammo=30,reserve=90,reloading=false,playing=false,lastShot=0,recoil=0;
  let yaw=0,pitch=0,vy=0,onGround=true,keys={},lastMX=null,lastMY=null,round=1,roundResetting=false;

  const AudioCtx=window.AudioContext||window.webkitAudioContext;let actx=null;
  function shootSfx(vol=0.28){
    try{
      if(!actx)actx=new AudioCtx();if(actx.state==="suspended")actx.resume();
      const n=actx.currentTime,b=actx.createBuffer(1,actx.sampleRate*0.1,actx.sampleRate),d=b.getChannelData(0);
      for(let i=0;i<d.length;i++)d[i]=(Math.random()*2-1)*Math.exp(-i/(d.length/4));
      const s=actx.createBufferSource();s.buffer=b;
      const g=actx.createGain();g.gain.setValueAtTime(vol,n);g.gain.exponentialRampToValueAtTime(0.01,n+0.1);
      s.connect(g);g.connect(actx.destination);s.start(n);
    }catch(e){}
  }

  function showBanner(text, ms=1300){
    banner.textContent=text;banner.style.display="block";
    setTimeout(()=>banner.style.display="none",ms);
  }

  function addTracer(from, to, color){
    const geo=new THREE.BufferGeometry().setFromPoints([from, to]);
    const mat=new THREE.LineBasicMaterial({color});
    const line=new THREE.Line(geo, mat);
    scene.add(line);
    tracers.push({line, life:0.08});
  }

  function createBot(team, x, z){
    const g=new THREE.Group();
    const color=team==="TR"?0xb91c1c:0x2563eb;
    const torso=new THREE.Mesh(new THREE.BoxGeometry(0.85,1.15,0.5),new THREE.MeshStandardMaterial({color}));torso.position.y=1.35;
    const head=new THREE.Mesh(new THREE.BoxGeometry(0.5,0.5,0.5),new THREE.MeshStandardMaterial({color:0xf1c27d}));head.position.y=2.2;
    const legs=new THREE.Mesh(new THREE.BoxGeometry(0.75,0.8,0.45),new THREE.MeshStandardMaterial({color:0x374151}));legs.position.y=0.4;
    const bGun=new THREE.Mesh(new THREE.BoxGeometry(0.1,0.12,0.7),new THREE.MeshStandardMaterial({color:0x111111}));bGun.position.set(0.42,1.45,0.45);
    g.add(torso,head,legs,bGun);
    g.position.set(x,0,z);scene.add(g);
    return {team,mesh:g,torso,head,hp:100,alive:true,dir:Math.random()*Math.PI*2,spd:3.2+Math.random()*1.4,moveT:0,fireCd:0.8+Math.random()*1.2};
  }

  function updateAliveHUD(){
    const ctA=1+bots.filter(b=>b.team==="CT"&&b.alive).length;
    const trA=bots.filter(b=>b.team==="TR"&&b.alive).length;
    ctAliveEl.textContent=ctA;
    trAliveEl.textContent=trA;
    roundEl.textContent=round;
    if(trA===0 && !roundResetting){
      roundResetting=true;
      round++;
      showBanner("VITÓRIA CT! Próximo Round...",1400);
      setTimeout(()=>resetRound(),1400);
    }
  }

  function resetRound(msg){
    bots.forEach(b=>scene.remove(b.mesh));
    bots=[];
    tracers.forEach(t=>scene.remove(t.line));
    tracers=[];
    hp=100;ammo=30;reserve=90;reloading=false;
    hpEl.textContent=hp;ammoEl.textContent=ammo;resEl.textContent=reserve;
    gun.rotation.x=0;
    camera.position.set(0,1.7,28);
    yaw=0;pitch=0;vy=0;onGround=true;
    const ctSpawns=[[-8,28],[-4,28],[4,28],[8,28]];
    const trSpawns=[[-10,-28],[-5,-28],[0,-28],[5,-28],[10,-28]];
    ctSpawns.forEach(p=>bots.push(createBot("CT",p[0],p[1])));
    trSpawns.forEach(p=>bots.push(createBot("TR",p[0],p[1])));
    roundResetting=false;
    updateAliveHUD();
    if(msg)showBanner(msg,900);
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

  const raycaster=new THREE.Raycaster();
  function shoot(){
    const now=performance.now();
    if(!playing||reloading||ammo<=0||now-lastShot<110||roundResetting)return;
    lastShot=now;ammo--;ammoEl.textContent=ammo;if(ammo===0)reload();
    shootSfx(0.3);recoil=0.14;flash.visible=true;setTimeout(()=>flash.visible=false,45);
    raycaster.setFromCamera(new THREE.Vector2(0,0),camera);
    const targets=[];
    bots.filter(b=>b.team==="TR"&&b.alive).forEach(b=>targets.push(b.head,b.torso));
    const hits=raycaster.intersectObjects(targets);
    if(hits.length>0){
      const obj=hits[0].object;const bot=bots.find(b=>b.head===obj||b.torso===obj);
      if(bot){
        bot.hp-=(obj===bot.head?100:34);
        hm.style.opacity=1;setTimeout(()=>hm.style.opacity=0,110);
        if(bot.hp<=0){
          bot.alive=false;scene.remove(bot.mesh);kills++;killsEl.textContent=kills;
          updateAliveHUD();
        }
      }
    }
  }

  btn.addEventListener("click",function(){
    playing=true;
    ov.style.display="none";hud.style.display="block";ch.style.display="block";
    lastMX=null;lastMY=null;
    resetRound("ROUND 1");
    window.focus();
  });

  document.addEventListener("mousemove",function(e){
    if(!playing)return;
    if(lastMX!==null){
      yaw-=(e.clientX-lastMX)*0.005;
      pitch=Math.max(-1.3,Math.min(1.3,pitch-(e.clientY-lastMY)*0.004));
    }
    lastMX=e.clientX;lastMY=e.clientY;
  });
  document.addEventListener("mousedown",function(e){if(e.button===0&&playing)shoot();});
  document.addEventListener("keydown",function(e){
    const k=e.key.toLowerCase();keys[k]=true;
    if(k==="r")reload();
    if(k===" "&&onGround&&playing){e.preventDefault();vy=8;onGround=false;}
    if(k==="escape"&&playing){playing=false;ov.style.display="flex";hud.style.display="none";ch.style.display="none";}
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

    if(playing && !roundResetting){
      if(keys["arrowleft"])yaw+=2.4*dt;
      if(keys["arrowright"])yaw-=2.4*dt;
      camera.rotation.order="YXZ";camera.rotation.y=yaw;camera.rotation.x=pitch+recoil*0.25;
      recoil=Math.max(0,recoil-dt*1.1);gun.position.z=-0.55+recoil*0.6;
      const fx=-Math.sin(yaw),fz=-Math.cos(yaw),rx=Math.cos(yaw),rz=-Math.sin(yaw);
      let mx=0,mz=0;
      if(keys["w"]||keys["arrowup"]){mx+=fx;mz+=fz;}
      if(keys["s"]||keys["arrowdown"]){mx-=fx;mz-=fz;}
      if(keys["d"]){mx+=rx;mz+=rz;}
      if(keys["a"]){mx-=rx;mz-=rz;}
      const len=Math.hypot(mx,mz);if(len>0){mx=mx/len*9*dt;mz=mz/len*9*dt;}
      const nx=camera.position.x+mx,nz=camera.position.z+mz;
      if(!colliders.some(c=>nx>c.minX&&nx<c.maxX&&camera.position.z>c.minZ&&camera.position.z<c.maxZ))camera.position.x=nx;
      if(!colliders.some(c=>camera.position.x>c.minX&&camera.position.x<c.maxX&&nz>c.minZ&&nz<c.maxZ))camera.position.z=nz;
      vy-=22*dt;camera.position.y+=vy*dt;
      if(camera.position.y<=1.7){camera.position.y=1.7;vy=0;onGround=true;}

      bots.forEach(b=>{
        if(!b.alive)return;
        b.moveT-=dt;
        if(b.moveT<=0){b.dir+=Math.random()*2-1;b.moveT=1.0+Math.random()*1.5;}
        const bx=b.mesh.position.x+Math.cos(b.dir)*b.spd*dt,bz=b.mesh.position.z+Math.sin(b.dir)*b.spd*dt;
        if(Math.abs(bx)<37&&Math.abs(bz)<37&&!colliders.some(c=>bx>c.minX&&bx<c.maxX&&bz>c.minZ&&bz<c.maxZ)){
          b.mesh.position.x=bx;b.mesh.position.z=bz;
        }else b.dir+=Math.PI;

        // Encontrar alvo mais próximo do time oposto
        let target=null,bestDist=Infinity,isPlayer=false;
        if(b.team==="TR"){
          const pd=Math.hypot(camera.position.x-b.mesh.position.x,camera.position.z-b.mesh.position.z);
          bestDist=pd;target=camera.position;isPlayer=true;
        }
        bots.forEach(other=>{
          if(!other.alive||other.team===b.team)return;
          const d=Math.hypot(other.mesh.position.x-b.mesh.position.x,other.mesh.position.z-b.mesh.position.z);
          if(d<bestDist){bestDist=d;target=other;isPlayer=false;}
        });

        if(target){
          const tx=isPlayer?target.x:target.mesh.position.x;
          const tz=isPlayer?target.z:target.mesh.position.z;
          b.mesh.lookAt(tx,0,tz);
          b.fireCd-=dt;
          if(bestDist<45 && b.fireCd<=0){
            b.fireCd=0.85+Math.random()*0.9;
            const from=new THREE.Vector3(b.mesh.position.x,1.5,b.mesh.position.z);
            const to=new THREE.Vector3(tx+(Math.random()-0.5)*1.1,1.4+(Math.random()-0.5)*0.5,tz+(Math.random()-0.5)*1.1);
            addTracer(from,to,b.team==="TR"?0xff4444:0x38bdf8);
            shootSfx(0.1);
            if(Math.random()<0.42){
              if(isPlayer){
                hp=Math.max(0,hp-18);
                hpEl.textContent=hp;
                dmgFlash.style.opacity=1;setTimeout(()=>dmgFlash.style.opacity=0,140);
                if(hp<=0){
                  resetRound("VOCÊ MORREU! Reiniciando...");
                  return;
                }
              }else{
                target.hp-=28;
                if(target.hp<=0){
                  target.alive=false;scene.remove(target.mesh);
                  updateAliveHUD();
                }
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
