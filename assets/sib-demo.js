(() => {
  const root = document.querySelector('#sib-demo');
  if (!root) return;
  const get = selector => root.querySelector(selector);
  const svg = get('svg'), slider = get('input'), play = get('[data-play]');
  const tabs = [...root.querySelectorAll('.sib-switch button')];
  // Illustrative scores only, in sentiment, intensity, breadth order.
  const path = [[2,8,1],[2,7,2],[3,7,3],[4,6,3],[4,5,5],[6,5,6],[7,4,6],[7,3,8],[9,3,9]];
  const names = ['Sentiment','Intensity','Breadth'];
  const colors = ['var(--s)','var(--i)','var(--b)'];
  const reduced = matchMedia('(prefers-reduced-motion: reduce)');
  const home = .61;
  let angle = home, timer, drag, frame;
  const ns = 'http://www.w3.org/2000/svg';
  function draw() {
    const n = Number(slider.value);
    const c = Math.cos(angle), s = Math.sin(angle);
    const project = ([x,y,z]) => [180 + 16*((x-5)*c+(z-5)*s),
      142 - 15*(y-5) + 6*((x-5)*s-(z-5)*c)];
    const coords = p => project(p).join(',');
    const group = document.createDocumentFragment();
    function add(tag,attrs,label) {
      const node = document.createElementNS(ns,tag);
      for (const [k,v] of Object.entries(attrs)) node.setAttribute(k,v);
      if (label) node.textContent = label;
      group.append(node);
      return node;
    }
    function line(a,b,color,width,opacity) {
      add('polyline',{points:coords(a)+' '+coords(b),fill:'none',stroke:color,'stroke-width':width,opacity});
    }
    const zero = [0,0,0];
    for (let i=0;i<3;i++) {
      const j=(i+1)%3, k=(i+2)%3;
      const plane = (u,v) => {const p=[0,0,0]; p[j]=u; p[k]=v; return p;};
      add('polygon',{points:[[0,0],[10,0],[10,10],[0,10]].map(([u,v])=>coords(plane(u,v))).join(' '),fill:colors[i],opacity:.055});
      for(let t=2;t<=10;t+=2) {
        line(plane(t,0),plane(t,10),'currentColor',.8,.18);
        line(plane(0,t),plane(10,t),'currentColor',.8,.18);
      }
    }
    names.forEach((name,i)=>{
      const end=[0,0,0]; end[i]=10;
      line(zero,end,colors[i],2,.85);
      const [x,y]=project(end);
      add('text',{x:Math.min(298,Math.max(62,x)),y:y+(i===1?-12:20),'text-anchor':'middle',
        'font-size':14,'font-weight':650,fill:colors[i]},name);
    });
    const point=path[n];
    for(let i=0;i<3;i++){
      const foot=point.slice(); foot[i]=0;
      line(point,foot,colors[i],1.3,.65);
    }
    add('polyline',{points:path.map(coords).join(' '),stroke:'currentColor',opacity:.28,'stroke-dasharray':'4 4',fill:'none','stroke-width':2});
    add('polyline',{points:path.slice(0,n+1).map(coords).join(' '),stroke:'var(--accent)','stroke-width':3.5,fill:'none','stroke-linejoin':'round'});
    path.forEach((p,i)=>{
      const [cx,cy]=project(p);
      const dot=add('circle',{cx,cy,r:i===n?7:4.7,fill:i===n?'#e79b31':i<n?'#15634f':'#99aba6',stroke:'white','stroke-width':1.6,'data-step':i});
      const title=document.createElementNS(ns,'title');
      title.textContent=describe(i);
      dot.append(title);
    });
    svg.replaceChildren(group);
    get('output').textContent='Period '+(n+1)+' / 9';
    slider.setAttribute('aria-valuetext',describe(n));
  }
  function describe(i) {
    if (i===0) return 'Period 1, starting point';
    const changes = names.map((name,k)=>{
      const difference = path[i][k] - path[i-1][k];
      return name + (difference>0 ? ' rises' : difference<0 ? ' falls' : ' stays the same');
    });
    return 'Period '+(i+1)+' compared with the previous period. '+changes.join(', ');
  }
  function stop(){
    clearInterval(timer); timer=null;
    cancelAnimationFrame(frame);
    play.textContent='Play';
  }
  play.onclick=()=>{
    if(timer) return stop();
    if(slider.value==='8') slider.value=0;
    play.textContent='Pause';
    draw();
    const start=performance.now(), initial=angle;
    function turn(now){
      angle=initial+.46*Math.sin((now-start)/2600);
      draw();
      if (!reduced.matches) frame=requestAnimationFrame(turn);
    }
    if(!reduced.matches) frame=requestAnimationFrame(turn);
    timer=setInterval(()=>{
      slider.stepUp(); draw();
      if(slider.value==='8') stop();
    },900);
  };
  slider.oninput=()=>{stop();draw();};
  get('[data-reset]').onclick=()=>{stop();angle=home;slider.value=8;draw();};
  svg.onpointerdown=e=>{
    stop();
    drag={x:e.clientX,angle,step:e.target.dataset.step};
    svg.setPointerCapture(e.pointerId);
  };
  svg.onpointermove=e=>{
    if(!drag) return;
    angle=drag.angle+(e.clientX-drag.x)*.012;
    draw();
  };
  svg.onpointerup=e=>{
    if(drag && drag.step!==undefined && Math.abs(e.clientX-drag.x)<5) slider.value=drag.step;
    drag=null;draw();
  };
  svg.onpointercancel=()=>{drag=null;};
  tabs.forEach(tab=>tab.onclick=()=>{
    stop();
    tabs.forEach(t=>{
      t.setAttribute('aria-pressed',String(t===tab));
      document.getElementById(t.getAttribute('aria-controls')).hidden=t!==tab;
    });
  });
  document.addEventListener('visibilitychange',()=>{if(document.hidden) stop();});
  draw();
  root.querySelectorAll('.sib-switch,.sib-plot,.sib-controls').forEach(el=>el.hidden=false);
})();
