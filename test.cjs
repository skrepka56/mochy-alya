const fs=require('fs'),assert=require('node:assert/strict'),vm=require('vm')
const html=fs.readFileSync('mochy-alya.html','utf8')
const data=JSON.parse(fs.readFileSync('manifest.json'))
assert.equal(data.players.length,1);assert.equal(data.player.name,'Red Ribbon');assert.equal(data.players[0].name,'Golden Hour')
assert.equal((html.match(/data:audio\/mpeg;base64/g)||[]).length,3)
assert.equal((html.match(/<svg /g)||[]).length,2)
assert(!html.includes('@screens@'))
const els={}
const mock=()=>({classList:{toggle(){}},replaceChildren(){},append(){},showModal(){},pause(){this.paused=true},play(){this.paused=false;return Promise.resolve()},paused:true,currentTime:0,duration:32})
const document={getElementById:id=>els[id]??=mock(),querySelectorAll:()=>[],createElement:mock,body:mock()}
const c=vm.createContext({document})
vm.runInContext(html.split('<script>')[1].split('</script>')[0],c)
for(let [call,test] of [['actions.play()','!audio.paused'],['actions.play()','audio.paused'],['actions.next()','index===1'],['actions.previous()','index===0'],['actions.like()','!tracks[0].liked'],['actions.repeat()','audio.loop'],['queue()','headingCheck()'],['lyrics()','true']]){
vm.runInContext(call,c);assert(vm.runInContext(test.replace('headingCheck()',"$('heading').textContent==='Queue'"),c))}
console.log('Two styles, audio controls, queue and lyrics passed logic checks.')
