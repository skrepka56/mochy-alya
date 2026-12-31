const sharp=require('sharp');
const icons={
like:'M12 21S2 14 2 8.4C2 3 8 1 12 6C16 1 22 3 22 8.4C22 14 12 21 12 21Z',
previous:'M4 4H6V20H4ZM19 4Q20 3.4 20 5V19Q20 20.6 19 20L7 12Z',
next:'M20 4H18V20H20ZM5 4Q4 3.4 4 5V19Q4 20.6 5 20L17 12Z',
pause:'M5 3H10V21H5ZM14 3H19V21H14Z',play:'M6 3Q6 1 8 2.5L21 11Q22 12 21 13L8 21.5Q6 23 6 21Z',
queue:'M3 6H4M3 12H4M3 18H4M8 6H21M8 12H21M8 18H21',
lyrics:'M8 17V6L20 3V15M8 9L20 6M8 17a3 2.5 0 1 1-6 0a3 2.5 0 1 1 6 0M20 15a3 2.5 0 1 1-6 0a3 2.5 0 1 1 6 0',
repeat:'M3 11V9Q3 6 6 6H21L18 3M21 6L18 9M21 13V15Q21 18 18 18H3L6 21M3 18L6 15',
shuffle:'M2 6H6C11 6 13 18 18 18H22L19 15M22 18L19 21M2 18H6Q8 18 10 15M14 9Q16 6 18 6H22L19 3M22 6L19 9',
down:'M3 8L12 16L21 8',more:'M4 12h.01M12 12h.01M20 12h.01',
bow:'M11 11Q1 0 1 7L1.5 13Q-1 25 10 16L12 14L14 16Q25 25 22.5 13L23 7Q23 0 13 11ZM10 10H14V15H10Z'}
const glyph=(id,c)=>{let fill=['pause','play','previous','next','like','bow'].includes(id)
return '<path d="'+icons[id]+'" stroke="'+c+'" stroke-linecap="round" stroke-linejoin="round" stroke-width="'+(fill?.65:id==='more'?3.5:1.9)+'" fill="'+(fill?c:'none')+'"/>'}
module.exports={glyph};
if(require.main===module)(async()=>{
for(let [key,c] of Object.entries({r:'#c1091c',g:'#ffb99a',w:'#fffafa',b:'#101011',d:'#492536'})){
for(let k of Object.keys(icons)){
if(!({r:['bow','like','more','down','repeat','shuffle'],g:['like','repeat','shuffle'],d:['play','pause'],b:['shuffle','previous','next','repeat','lyrics','queue'],w:['previous','next','play','pause','shuffle','repeat','more','down']}[key].includes(k)))continue;
await sharp(Buffer.from('<svg xmlns="http://www.w3.org/2000/svg" width="120" height="120" viewBox="0 0 24 24">'+glyph(k,c)+'</svg>')).png().toFile('module/ui/'+key+k+'.png')}
}
})()
