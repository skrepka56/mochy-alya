const sharp=require('sharp'),fs=require('fs');
(async()=>{
const assets=await Promise.all(['station','blue','duet'].map(k=>sharp('module/art/'+k+'.webp').png().toBuffer()));
let s='<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="1500" height="808"><defs><linearGradient id="bg" x2="1" y2="1"><stop stop-color="#2a335a"/><stop offset=".56" stop-color="#16172d"/><stop offset="1" stop-color="#381f3b"/></linearGradient><linearGradient id="veil" x2="0" y2="1"><stop stop-color="#12152c" stop-opacity=".42"/><stop offset=".4" stop-color="#12152c" stop-opacity="0"/><stop offset=".65" stop-color="#111328" stop-opacity=".92"/><stop offset="1" stop-color="#101129"/></linearGradient></defs><rect width="1500" height="808" fill="url(#bg)"/>';
function txt(x,y,t,size,c='#faf8ff',font='sans-serif',attr='font-weight="bold"'){s+='<text x="'+x+'" y="'+y+'" font-family="'+font+'" font-size="'+size+'" fill="'+c+'" '+attr+'>'+t+'</text>'}
assets.push(await sharp('module/banner.webp').png().toBuffer())
txt(64,103,'MOCHY MUSIC     /     03',16,'#ffc1d8','sans-serif','letter-spacing="3"')
txt(54,300,'Alya',125,'white','sans-serif','font-weight="bold" letter-spacing="-7"')
txt(60,428,'FM',146,'#ffb3ce','Liberation Serif','font-weight="bold" font-style="italic" letter-spacing="-5"')
txt(66,514,'School radio club',25,'#d1d4ec','sans-serif','')
txt(66,715,'SKREPKA56',14,'#bec5e5','sans-serif','letter-spacing="4"')
for(let i=0;i<3;i++){
let x=467+i*337,y=i===1?55:100;let accent=['#ffb3ce','#acdaff','#ffd2ac'][i]
s+='<g transform="translate('+x+' '+y+')"><defs><clipPath id="c'+i+'"><rect width="309" height="620" rx="34"/></clipPath><clipPath id="p'+i+'"><rect x="16" y="79" width="277" height="222" rx="20"/></clipPath></defs><rect width="309" height="620" rx="34" fill="'+['#121532','#263557','#593546'][i]+'" stroke="#080918" stroke-width="10"/>';
const pic=(j,x,y,w,h,clip)=>{s+='<image x="'+x+'" y="'+y+'" width="'+w+'" height="'+h+'" preserveAspectRatio="xMidYMid slice" clip-path="url(#'+clip+i+')" xlink:href="data:image/png;base64,'+assets[j].toString('base64')+'"/>'}
if(i===0){
 txt(20,54,'Alya FM',28)
 s+='<clipPath id="hero"><rect x="17" y="77" width="275" height="111" rx="18"/></clipPath><image x="17" y="77" width="275" height="111" clip-path="url(#hero)" preserveAspectRatio="xMidYMid slice" xlink:href="data:image/png;base64,'+assets[3].toString('base64')+'"/><rect x="17" y="204" width="275" height="42" fill="#ffffff15" rx="17"/><rect x="17" y="260" width="75" height="35" rx="15" fill="#ffb3ce23"/>'
 txt(36,230,'Search music',14,'#cecce2','sans-serif','')
 txt(30,282,'Recent',12,accent);txt(116,282,'Favorites',12);txt(218,282,'Discover',12)
 for(let j=0;j<3;j++){let y=321+j*69;pic(j,20,y,54,54,'c');txt(87,y+21,['First Snow','Open Window','Four Hands'][j],16);txt(87,y+41,'Studio Club',12,'#bec5e5');txt(265,y+29,'•••',10)}
 s+='<rect x="14" y="538" width="281" height="59" rx="25" fill="#ffffff13"/><circle cx="228" cy="568" r="18" fill="#ffb3ce"/><path d="M225 561v14m6-14v14" stroke="#18172a" stroke-width="4"/>'
 pic(0,27,548,39,39,'c');txt(78,572,'First Snow',14);txt(183,574,'♡',18,accent);txt(261,573,'▶',14);s+='</g>';continue}
 if(i===2)pic(0,0,0,309,620,'c')
s+='<rect width="309" height="620" rx="34" fill="url(#veil)"/>'
if(i===1){
 pic(3,16,79,277,115,'p')
 s+='<clipPath id="disc"><circle cx="154" cy="220" r="72"/></clipPath><circle cx="154" cy="220" r="94" fill="#121522" stroke="#353748" stroke-width="6"/><image x="82" y="148" width="144" height="144" clip-path="url(#disc)" preserveAspectRatio="xMidYMid slice" xlink:href="data:image/png;base64,'+assets[1].toString('base64')+'"/><circle cx="154" cy="220" r="10" fill="#121522"/>'}
txt(154,39,['SIDE A   /   LAST TRAIN','FM   /   STUDIO','FM A   /   LAST TRAIN'][i],10,'white','sans-serif','text-anchor="middle" letter-spacing="2"')
s+='<path d="M23 31l7 7 7-7M270 31h15m-15 7h15m-10-10v6m6 1v6" fill="none" stroke="white" stroke-width="2"/>'
txt(20,337,'ALYA FM',10,accent)
for(let k=0;k<33;k++){let h=4+Math.sin(k*k)**2*14;s+='<rect x="'+(111+k*5.4)+'" y="'+(333-h/2)+'" width="3" height="'+h+'" rx="1.5" fill="'+accent+'"/>'}
pic(i,20,356,46,46,'c')
txt(78,377,['First Snow','Open Window','Four Hands'][i],18)
txt(78,397,'Studio Club',11,'#d3d6ec','sans-serif','')
txt(261,390,'♡',24,accent)
s+='<path d="M20 423H289" stroke="#51536a" stroke-width="4"/><path d="M20 423H138" stroke="'+accent+'" stroke-width="4"/>'
txt(20,443,'0:12',10);txt(263,443,i?'0:26':'0:32',10)
s+='<circle cx="155" cy="485" r="28" fill="'+accent+'"/><path d="M148 475v20m13 0v-20" stroke="#18172a" stroke-width="6"/><path fill="white" d="M92 476v18l-14-9Zm-17 0h2v18h-2ZM218 476v18l14-9Zm17 0h-2v18h2Z"/>'
txt(23,492,'⇄',21);txt(267,492,'↻',21)
for(let k=0;k<4;k++)s+='<circle cx="'+(37+k*78)+'" cy="553" r="17" fill="#292b43"/>'
s+='<path d="M29 547h16v10H34l-5 4Z M109 551v5m4-10v14m4-11v9m4-7v5 M263 548h16m-16 5h16m-16 5h10" fill="none" stroke="white" stroke-width="1.6"/><path d="M186 553h2m4 0h2m4 0h2" stroke="white" stroke-width="3"/><path d="M39 600H270" stroke="#4e5067" stroke-width="3"/><path d="M39 600H181" stroke="#dae1fa" stroke-width="3"/></g>'
}
await sharp(Buffer.from(s+'</svg>')).png().toFile('players.png')
})()
