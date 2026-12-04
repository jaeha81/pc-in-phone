const apps=document.querySelector('#apps'), viewer=document.querySelector('#viewer'), frame=document.querySelector('#frame');
function appButton(item){const b=document.createElement('button');b.className='app';b.innerHTML=`<span class="app-icon">${item.icon||'○'}</span>${item.name}`;b.onclick=()=>{if(item.kind==='ask'||item.url==='#ask'){document.querySelector('#ask').hidden=false;document.querySelector('#ask').scrollIntoView()}else{frame.src=item.url;viewer.hidden=false}};return b}
fetch('/api/apps').then(r=>r.json()).then(list=>list.forEach(x=>apps.append(appButton(x)))).catch(()=>apps.textContent='목록을 읽지 못했습니다.');
document.querySelector('#close-viewer').onclick=()=>{frame.src='about:blank';viewer.hidden=true};
document.querySelector('#token-button').onclick=()=>{const value=prompt('PC에 표시된 비밀 코드를 입력하세요.');if(value)localStorage.setItem('pc-in-phone-token',value)};
if('serviceWorker'in navigator)navigator.serviceWorker.register('/sw.js');
