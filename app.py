import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Flappy Bird Clone", page_icon="🐤", layout="centered")

st.markdown(
    """
    <style>
    .block-container {max-width: 760px; padding-top: 1.5rem; padding-bottom: 1rem;}
    [data-testid="stHeader"], footer {visibility: hidden;}
    </style>
    """,
    unsafe_allow_html=True,
)
st.title("🐤 Flappy Bird")
st.caption("Tap, click, or press Space to flap. Fly through the pipes and beat your best score.")

game = r"""
<!doctype html>
<html>
<head>
<meta name="viewport" content="width=device-width, initial-scale=1, maximum-scale=1, user-scalable=no">
<style>
*{box-sizing:border-box}body{margin:0;background:#f4f8fb;font-family:system-ui,-apple-system,Segoe UI,sans-serif;color:#133044}
.wrap{width:min(100%,600px);margin:auto;text-align:center}
canvas{display:block;width:100%;height:auto;aspect-ratio:3/4;border-radius:18px;box-shadow:0 14px 38px #17324a25;touch-action:manipulation;background:#72c9ee;outline:none}
.hint{font-size:13px;color:#526a7a;margin:10px 0 0}
</style>
</head>
<body><div class="wrap">
<canvas id="game" width="600" height="800" tabindex="0" aria-label="Flappy Bird game. Click, tap, or press Space to flap."></canvas>
<p class="hint">Click or tap the game, or press Space / ↑ to flap. Press R to restart.</p>
</div>
<script>
(() => {
 const c=document.getElementById('game'), ctx=c.getContext('2d'), W=600,H=800;
 let birdY, velocity, pipes, score, best=Number(localStorage.getItem('flappyBest')||0), state;
 const birdX=145, radius=19, gravity=.43, flap=-8.1, pipeW=82, gap=205, speed=3.4;
 function reset(){birdY=H*.46;velocity=0;pipes=[];score=0;state='ready';}
 function addPipe(){let top=110+Math.random()*350;pipes.push({x:W+10,top,scored:false});}
 function flapBird(){if(state==='over'){reset();state='playing';velocity=flap;return}if(state==='ready')state='playing';velocity=flap;}
 function roundRect(x,y,w,h,r,color){ctx.fillStyle=color;ctx.beginPath();ctx.roundRect(x,y,w,h,r);ctx.fill()}
 function draw(){
  const sky=ctx.createLinearGradient(0,0,0,H);sky.addColorStop(0,'#70cff0');sky.addColorStop(1,'#d5f5ff');ctx.fillStyle=sky;ctx.fillRect(0,0,W,H);
  // soft clouds
  ctx.fillStyle='#ffffff99';[[85,135,45],[400,225,58],[270,80,30]].forEach(([x,y,r])=>{ctx.beginPath();ctx.arc(x,y,r,0,Math.PI*2);ctx.arc(x+r*.8,y+7,r*.7,0,Math.PI*2);ctx.fill()});
  // distant hills
  ctx.fillStyle='#9ce0bd';ctx.beginPath();ctx.moveTo(0,620);ctx.quadraticCurveTo(150,535,300,620);ctx.quadraticCurveTo(440,530,600,610);ctx.lineTo(600,800);ctx.lineTo(0,800);ctx.fill();
  // pipes
  pipes.forEach(p=>{const bottomY=p.top+gap;roundRect(p.x,0,pipeW,p.top-18,10,'#18a86b');roundRect(p.x-7,p.top-24,pipeW+14,24,7,'#118b5a');roundRect(p.x,bottomY+18,pipeW,H-bottomY-18,10,'#18a86b');roundRect(p.x-7,bottomY,pipeW+14,24,7,'#118b5a')});
  // ground
  ctx.fillStyle='#f1d486';ctx.fillRect(0,H-38,W,38);ctx.fillStyle='#79c95b';ctx.fillRect(0,H-42,W,10);
  // bird shadow and body
  ctx.save();ctx.translate(birdX,birdY);ctx.rotate(Math.max(-.35,Math.min(.55,velocity*.045)));
  ctx.fillStyle='#e5a92b';ctx.beginPath();ctx.ellipse(0,3,radius+2,radius,0,0,Math.PI*2);ctx.fill();
  ctx.fillStyle='#ffd447';ctx.beginPath();ctx.arc(0,0,radius,0,Math.PI*2);ctx.fill();
  ctx.fillStyle='#f3b72f';ctx.beginPath();ctx.ellipse(-5,7,10,6,-.25,0,Math.PI*2);ctx.fill();
  ctx.fillStyle='#fff';ctx.beginPath();ctx.arc(8,-6,6.5,0,Math.PI*2);ctx.fill();ctx.fillStyle='#163347';ctx.beginPath();ctx.arc(10,-6,2.7,0,Math.PI*2);ctx.fill();
  ctx.fillStyle='#f47b43';ctx.beginPath();ctx.moveTo(15,0);ctx.lineTo(30,5);ctx.lineTo(15,9);ctx.closePath();ctx.fill();ctx.restore();
  if(state==='playing'){ctx.fillStyle='#fff';ctx.font='bold 58px system-ui';ctx.textAlign='center';ctx.shadowColor='#17324a88';ctx.shadowBlur=5;ctx.fillText(score,W/2,90);ctx.shadowBlur=0}
  if(state==='ready'||state==='over'){
   ctx.fillStyle='#12334acc';roundRect(75,270,450,210,24,'#ffffffed');
   ctx.textAlign='center';ctx.fillStyle='#12334a';ctx.font='bold 38px system-ui';ctx.fillText(state==='ready'?'FLAPPY BIRD':'GAME OVER',W/2,330);
   ctx.font='600 23px system-ui';ctx.fillText(state==='ready'?'Tap or press Space to start':'Score: '+score+'   Best: '+best,W/2,378);
   ctx.fillStyle='#157dce';roundRect(180,405,240,52,16,'#1686d5');ctx.fillStyle='#fff';ctx.font='bold 19px system-ui';ctx.fillText(state==='ready'?'PLAY':'PLAY AGAIN',W/2,439);
  }
  if(state==='playing'){velocity+=gravity;birdY+=velocity;if(Math.random()<.012&&(!pipes.length||pipes[pipes.length-1].x<W-270))addPipe();pipes.forEach(p=>{p.x-=speed;if(!p.scored&&p.x+pipeW<birdX){p.scored=true;score++;if(score>best){best=score;localStorage.setItem('flappyBest',best)}}});
   pipes=pipes.filter(p=>p.x+pipeW>0);
   const hitPipe=pipes.some(p=>birdX+radius>p.x&&birdX-radius<p.x+pipeW&&(birdY-radius<p.top||birdY+radius>p.top+gap));
   if(hitPipe||birdY-radius<0||birdY+radius>H-42)state='over';
  }
  requestAnimationFrame(draw);
 }
 c.addEventListener('pointerdown',e=>{e.preventDefault();flapBird()});
 window.addEventListener('keydown',e=>{if(e.code==='Space'||e.code==='ArrowUp'){e.preventDefault();flapBird()}if(e.key.toLowerCase()==='r'){reset();state='playing'}});
 reset();draw();
})();
</script></body></html>
"""
components.html(game, height=850, scrolling=False)
st.caption("Built with Python and Streamlit. Original desktop version uses Pygame.")
