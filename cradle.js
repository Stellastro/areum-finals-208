/* 양 끝 추를 드래그하는 뉴턴의 요람. 충돌 시 반대 끝으로 운동을 전달합니다. */
(() => {
'use strict';
window.mountCradle = function(host) {
  host.innerHTML = `<svg class="cradle" viewBox="0 0 520 320" aria-label="뉴턴의 요람. 양 끝 추를 잡아 바깥쪽으로 당긴 후 놓으세요.">
    <defs><radialGradient id="ball-shade" cx="32%" cy="27%" r="75%"><stop offset="0" stop-color="#e6dbfa"/><stop offset="0.55" stop-color="#bca3df"/><stop offset="1" stop-color="#9474bf"/></radialGradient></defs>
    <path class="cradle-frame" d="M105 275 L105 56 Q105 39 123 39 H397 Q415 39 415 56 V275"/>
    <path class="cradle-base" d="M84 278 H436"/>
    ${[184,222,260,298,336].map((x,i)=>`<g data-bob="${i}"><line class="cradle-string" x1="${x}" y1="51" x2="${x}" y2="217"/><g class="bob ${i===0||i===4?'grabbable':''}" ${i===0||i===4?`tabindex="0" role="button" aria-label="${i===0?'왼쪽':'오른쪽'} 추. 드래그하거나 방향키로 당기고 스페이스로 놓기"`:''} transform="translate(${x} 217)"><circle class="hit-area" r="27"/><circle class="ball" r="19"/></g></g>`).join('')}
  </svg><div class="cradle-help">양 끝 추를 잡아 당겼다 놓아 보세요.<button class="cradle-reset" type="button">초기화</button></div>`;
  const svg=host.querySelector('svg'), bobs=[0,4].map(i=>host.querySelector(`[data-bob="${i}"]`));
  const pivots=[184,336], length=166, theta=[0,0], velocity=[0,0];
  let held=-1, pointerId=null, frame=0, last=0, disposed=false;
  function draw(){bobs.forEach((bob,i)=>{const x=pivots[i]+length*Math.sin(theta[i]),y=51+length*Math.cos(theta[i]);const line=bob.querySelector('line');line.setAttribute('x2',x);line.setAttribute('y2',y);bob.querySelector('.bob').setAttribute('transform',`translate(${x} ${y})`);});}
  function step(dt){
    if(held!==-1)return; // 잡고 있는 동안 다른 추도 멈춥니다.
    for(let i=0;i<2;i++){
      const before=theta[i];
      velocity[i]+=(-13*Math.sin(theta[i])-.045*velocity[i])*dt;
      theta[i]+=velocity[i]*dt;
      if((i===0 && before<0 && theta[i]>=0)||(i===1 && before>0 && theta[i]<=0)){
        const incoming=velocity[i];theta[i]=0;velocity[i]=0;
        velocity[1-i]=incoming*.997;
      }
      if(Math.abs(theta[i])<.0005&&Math.abs(velocity[i])<.003){theta[i]=0;velocity[i]=0;}
    }
  }
  function tick(now){if(disposed)return;const elapsed=last?Math.min((now-last)/1000,.04):0;last=now;const steps=Math.max(1,Math.ceil(elapsed/.004));for(let j=0;j<steps;j++)step(elapsed/steps);draw();frame=requestAnimationFrame(tick);}
  function setFromPointer(e,i){const matrix=svg.getScreenCTM();if(!matrix)return;const pt=new DOMPoint(e.clientX,e.clientY).matrixTransform(matrix.inverse());const angle=Math.atan2(pt.x-pivots[i],pt.y-51);theta[i]=i===0?Math.max(-1.35,Math.min(0,angle)):Math.min(1.35,Math.max(0,angle));velocity[i]=0;draw();}
  bobs.forEach((bob,i)=>{
    const grip=bob.querySelector('.bob');
    grip.addEventListener('pointerdown',e=>{if(e.button!==0||held!==-1)return;e.preventDefault();held=i;pointerId=e.pointerId;velocity.fill(0);grip.setPointerCapture(e.pointerId);grip.classList.add('held');setFromPointer(e,i);});
    grip.addEventListener('pointermove',e=>{if(held===i&&pointerId===e.pointerId)setFromPointer(e,i);});
    function release(e){if(held===i&&pointerId===e.pointerId){held=-1;pointerId=null;grip.classList.remove('held');last=0;}}
    grip.addEventListener('pointerup',release);grip.addEventListener('pointercancel',release);grip.addEventListener('lostpointercapture',release);
    grip.addEventListener('keydown',e=>{if(['ArrowLeft','ArrowRight',' ','Enter'].includes(e.key))e.preventDefault();else return;
      if(e.key===' '||e.key==='Enter'){held=-1;pointerId=null;grip.classList.remove('held');return;}
      if(pointerId!==null)return;held=i;velocity.fill(0);theta[i]=i===0?Math.max(-1.35,Math.min(0,theta[i]+(e.key==='ArrowLeft'?-.15:.15))):Math.max(0,Math.min(1.35,theta[i]+(e.key==='ArrowRight'?.15:-.15)));grip.classList.add('held');draw();
    });
    grip.addEventListener('blur',()=>{if(held===i&&pointerId===null){held=-1;grip.classList.remove('held');}});
  });
  host.querySelector('button').onclick=()=>{theta.fill(0);velocity.fill(0);held=-1;pointerId=null;host.querySelectorAll('.held').forEach(el=>el.classList.remove('held'));draw();};
  draw();frame=requestAnimationFrame(tick);
  window.disposeCradle=()=>{disposed=true;cancelAnimationFrame(frame);};
};
})();
