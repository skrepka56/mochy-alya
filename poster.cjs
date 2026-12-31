const sharp=require('sharp'),fs=require('fs'),{glyph}=require('./icons.cjs')
const img=p=>'data:image/webp;base64,'+fs.readFileSync(p).toString('base64')
function screen(g){
 const n=g?'gold':'ribbon',ink=g?'#fffaf8':'#100e11',a=g?'#ffba9e':'#c1091c',muted=g?'#eecfd5':'#161016',s=g?'g':'r'
 let v='<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 500 1000" width="750" height="1500" data-kind="'+n+'"><defs><linearGradient id="glass'+s+'" x2="0" y2="1"><stop stop-color="#926272" stop-opacity=".62"/><stop offset="1" stop-color="#583749" stop-opacity=".57"/></linearGradient><clipPath id="frame'+s+'"><rect width="500" height="1000" rx="28"/></clipPath></defs><g clip-path="url(#frame'+s+')">'
 function picture(p,x,y,w,h,cls=''){v+='<image class="'+cls+'" xlink:href="'+img(p)+'" x="'+x+'" y="'+y+'" width="'+w+'" height="'+h+'" preserveAspectRatio="xMidYMid slice"/>'}
 function rect(x,y,w,h,r,c,ext=''){v+='<rect x="'+x+'" y="'+y+'" width="'+w+'" height="'+h+'" rx="'+r+'" fill="'+c+'" '+ext+'/>'}
 function txt(t,x,y,z,c=ink,b=false,i=false,anchor='start',cls=''){v+='<text class="'+cls+'" x="'+x+'" y="'+y+'" font-size="'+z+'" font-family="DM Sans, sans-serif" font-weight="'+(b?700:400)+'" font-style="'+(i?'italic':'normal')+'" fill="'+c+'" text-anchor="'+anchor+'">'+t+'</text>'}
 function tap(name,start){v+=start?'<g data-action="'+name+'" role="button" aria-label="'+name+'" tabindex="0">':'</g>'}
 function icon(id,x,y,z,c=ink,action=id){tap(action,true);rect(x-27,y-27,54,54,0,'transparent');v+='<g class="glyph" transform="translate('+(x-z/2)+' '+(y-z/2)+') scale('+z/24+')">'+glyph(id,c)+'</g>';tap()}
 picture('module/art/'+n+'.webp',0,0,500,1000)
 icon('down',40,35,27,g?ink:a);txt('Alya FM',250,40,30,g?ink:a,true,true,'middle');icon('more',460,35,29,g?ink:a)
 if(g){
 rect(0,408,500,270,0,'url(#fade)'.replace('url(#fade)','transparent'))
 tap('lyrics',true);rect(24,460,452,211,10,'transparent')
 txt('The signal turns to silver',44,505,22,muted,false,false,'start','before')
 txt('Snow lands on',44,560,40,ink,true,false,'start','line1')
 txt('your sleeve',44,604,40,ink,true,false,'start','line2')
 txt('One more song before we leave',44,645,21,muted,false,false,'start','after');tap()
 rect(17,685,466,267,29,'url(#glassg)','stroke="#eed9e1" stroke-opacity=".5"')
 }
 let x=g?41:25,y=g?704:651,w=g?92:108
 v+='<clipPath id="thumb'+s+'"><rect x="'+x+'" y="'+y+'" width="'+w+'" height="'+w+'" rx="9"/></clipPath><g clip-path="url(#thumb'+s+')">'
 picture('snow.webp',x,y,w,w,'art');v+='</g>'
 txt('First Snow',x+w+18,y+(g?34:49),g?31:50,ink,true,true,'start','title')
 txt('Studio Club',x+w+18,y+(g?66:81),g?21:23,muted,false,false,'start','artist')
 icon('like',g?441:455,y+w/2,36,a)
 let sy=g?823:805,L=g?90:74,R=g?410:426,px=L+(R-L)*86/226
 txt('1:26',g?39:24,sy+6,17,ink,false,false,'start','elapsed');txt('3:46',g?461:476,sy+6,17,ink,false,false,'end','length')
 rect(L,sy-2.5,R-L,5,2.5,g?'#ac8792':'#e5bac2')
 rect(L,sy-2.5,px-L,5,2.5,a,'class="played"')
 v+='<g class="cursor" transform="translate('+px+' '+sy+')">'+(g?'<circle r="8" fill="'+a+'"/>':'<g transform="translate(-16 -16) scale(1.33)">'+glyph('bow',a)+'</g>')+'</g>'
 rect(L,sy-20,R-L,40,0,'transparent','class="seek"')
 let cy=g?888:880
 icon('shuffle',g?68:53,cy,27);icon('previous',g?156:144,cy,31)
 rect(g?211:196,cy-(g?39:36),g?78:108,g?78:72,38,a,'data-action="play"')
 icon('pause',250,cy,38,g?'#472637':'#fff','play')
 icon('next',g?344:356,cy,31);icon('repeat',g?432:447,cy,27)
 if(!g){rect(24,943,452,1.4,0,ink);rect(250,954,1,31,0,ink)
 for(let [key,name,xx] of [['lyrics','Lyrics',82],['queue','Queue',321]]){tap(key,true);rect(xx-40,945,183,53,0,'transparent');v+='<g transform="translate('+xx+' 959)">'+glyph(key,ink)+'</g>';txt(name,xx+32,978,19,ink,true);tap()}}
 return v+'</g></svg>'
}
let screens=[screen(false),screen(true)]
let code=fs.readFileSync('demo.template.html','utf8').replace('@screens@',screens.join('')).replace('@songs@',JSON.stringify(['station','blue','duet'].map(x=>'data:audio/mpeg;base64,'+fs.readFileSync(x+'.mp3').toString('base64')))).replace('@icons@',JSON.stringify(Object.fromEntries(['play','pause'].map(k=>[k,glyph(k,'currentColor')]))))
for(let k of ['400Regular','700Bold','700Bold_Italic'])code=code.replace('@'+k+'@',fs.readFileSync('module/fonts/DMSans_'+k+'.ttf').toString('base64'))
fs.writeFileSync('mochy-alya.html',code+'<!--'+fs.readFileSync('module/fonts/OFL.txt','utf8')+'-->')
;(async()=>{let inputs=await Promise.all(screens.map(async s=>{for(let v of s.match(/data:image\/webp;base64,[^"]+/g))s=s.replace(v,'data:image/png;base64,'+(await sharp(Buffer.from(v.split(',')[1],'base64')).png().toBuffer()).toString('base64'));return sharp(Buffer.from(s)).png().toBuffer()}))
await sharp({create:{width:1560,height:1540,channels:3,background:'#dedde1'}}).composite(inputs.map((input,i)=>({input,left:20+770*i,top:20}))).png().toFile('players.png')
})()
