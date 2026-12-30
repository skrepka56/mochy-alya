// DOM stand-ins test the event logic without a web server.
const assert=require('node:assert/strict'),fs=require('node:fs'),vm=require('node:vm');
const html=fs.readFileSync('mochy-alya.html','utf8');
class Element{
 constructor(){this.style={setProperty(){}};this.children=[];this.dataset={};this.classList={toggle(){},contains:s=>this.className?.includes(s)};this.paused=true;this.currentTime=0;this.duration=32}
 setAttribute(k,v){this[k]=v}
 append(...v){this.children.push(...v)}
 prepend(v){this.children.unshift(v)}
 replaceChildren(){this.children=[]}
 click(){this.onclick()}
 play(){this.paused=false;this.onplay()}
 pause(){this.paused=true;this.onpause()}
}
const map=Object.fromEntries([...html.matchAll(/ id="(\w+)"/g)].map(m=>[m[1],new Element()]));
const document={createElement:()=>new Element(),getElementById:id=>map[id],body:new Element(),querySelector:()=>new Element(),querySelectorAll:()=>[],addEventListener(){}};
const ctx=vm.createContext({document,Image:Element,URL,assert});
vm.runInContext(html.split('<script>')[1].split('</script>')[0],ctx);
const run=src=>vm.runInContext(src,ctx);
assert.equal(map.title.textContent,'First Snow');
assert.equal(map.scenes.children.length,4);
map.play.click();assert.equal(map.audio.paused,false);
map.seek.value=50;map.seek.oninput();assert.equal(map.audio.currentTime,16);
map.play.click();assert.equal(map.audio.paused,true);
map.next.click();assert.equal(map.title.textContent,'Open Window');
map.like.click();map.queue.click();assert.equal(map.items.children.length,3);
map.items.children[2].click();assert.equal(map.title.textContent,'Four Hands');
map.prev.click();assert.equal(map.like['aria-pressed'],'true');
map.lyrics.click();assert.equal(run('page'),'Lyrics');
map.down.click();assert.equal(run('page'),'');
map.scenes.children[2].click();assert.equal(run('scene'),2);
map.palette.children[1].click();assert.equal(run('shade'),1);
map.settings.click();assert.equal(map.panel.hidden,false);
map.close.click();assert.equal(map.panel.hidden,true);
map.repeat.click();assert.equal(map.audio.loop,true);
map.shuffle.click();assert.equal(run('shuffle'),true);
map.volume.value=40;map.volume.oninput();assert.equal(map.audio.volume,.4);
assert.equal((html.match(/data:audio\/mpeg;base64,/g)||[]).length,3);
console.log('Demo smoke checks passed');
map.down.click();assert.equal(map.home.hidden,false);
map.saved.click();assert.equal(map.library.children.length,1);
map.miniName.click();assert.equal(map.home.hidden,true);
map.scenes.children[3].click();assert.equal(map.studio.hidden,false);
map.peek.click();assert.equal(run('page'),'Queue');
map.down.click();map.down.click();map.recent.click();
map.filter.value='snow';map.filter.oninput();assert.equal(map.library.children.length,1);
console.log('Studio, search and favorites passed');
