import json, zipfile, pathlib
root=pathlib.Path('module')
def b(type,**kwargs):return dict(type=type,**kwargs)
def sp(n):return b('space',size=n)
def row(*blocks,gap=0):return b('row',blocks=blocks,gap=gap)
def btn(action,size=44,color='#FCF7FF',fill='#00000000'):return b('button',action=action,size=size,color=color,fill=fill)
grow=b('space',grow=True)
def info(size,muted):
 return b('column',gap=3,blocks=[b('title',size=size,weight='bold',align='start',color='#FFFAFF',lines=1),b('artist',size=14 if size>16 else 12,align='start',color=muted)])
pink='#FFB3CE'
ink='#FFFAFF'
night='#101129'
muted='#DBDDF7'
settings=[
 dict(key='accent',label='Ribbon color',type='select',default=pink,options=[dict(value=c,label=l) for c,l in [(pink,'Rose'),('#ABDEFF','Ice'),('#D2BCFF','Lilac'),('#FFD2AC','Apricot')]]),
 dict(key='snow',label='Snowfall',type='slider',min=0,max=1,step=.05,default=.2),
 *[dict(key=k,label=l,type='toggle',default=v) for k,l,v in [('flakes','Snow over player','true'),('wave','Audio visualizer','true'),('disc','Round album art','false'),('line','Current lyric','false'),('volume','Volume control','false')]]
]
a='$accent|'+pink
def label(s,size=11,col=muted,**kw):
 return b('text',text=s,size=size,color=col,weight='bold',align='start',spacing=.1,**kw)
def cover(n):
 return b('cover',width=n,height=n,corner=13,shape='rounded')
def switch(k,first,second):
 return [dict(first,**{'when':k}),dict(second,**{'when':'!'+k})]
def head(title):
 return [label(title,12,a),sp(15),row(cover(46),info(17,muted),gap=12),sp(14)]
def action(name,sz=42):
 return btn(name,sz,ink,'#1AFFFFFF')
def make(key,name,num,base):
 art='art/'+key+'.webp'
 shade=b('gradient',colors=['#63101935','#00101935','#06101935','#D90D1026','#FE0C0D20'])
 bg=[b('image',image=art),shade] if key=='station' else [b('image',image=art,blur=42),b('gradient',colors=[base,'#E8101227','#FF0C0D20'])]
 title=row(label('FM '+num+'   /   '+name.upper(),11,ink),btn('customise',40,ink,'#38111936'))
 song=row(*switch('disc',dict(cover(56),shape='circle'),cover(56)),info(21,muted),action('like',44),gap=12)
 wave=row(label('ALYA FM',10,a,wrap=True),b('visualizer',style='mirror',height=22,count=34,color=a,fill=.65),gap=14)
 status=[dict(wave,**{'when':'wave'}),b('text',text='{line}',color=ink,size=15,lines=1,align='start',**{'when':'line'}),sp(9),song,sp(12)]
 still=b('image',image=art,height=216,corner=26,fit='crop')
 main=[grow]+([] if key=='station' else [still,grow])+status
 controls=[b('progress',style='pill',seek=True,times=False,color=a,track='#45FFFFFF'),row(b('time',show='elapsed',align='start',size=12,color=muted),b('time',show='length',align='end',size=12,color=muted)),sp(6),
 row(btn('shuffle',42),grow,btn('previous',52),grow,btn('playPause',70,night,a),grow,btn('next',52),grow,btn('repeat',42)),sp(12),
 row(action('lyrics'),grow,action('audioLab'),grow,action('otherMenu'),grow,action('queue')),sp(8),
 b('volume',style='pill',icons=True,color=muted,track='#30FFFFFF',**{'when':'volume'}),sp(8)]
 pagebg=[b('image',image=art,blur=34),b('color',color='#D50F112A')]
 lines=dict(background=pagebg,dim=0,padding=24,scroll=True,blocks=head('LYRICS')+[b('lyrics',style='flow',height=300,size=23,weight='bold',color=muted,active=a,edgeFade=True,gap=16,activeScale=1.05,pastOpacity=.45,nextOpacity=.7,linesAbove=2,sweep=True,translation=True,seek=True)])
 queue=dict(background=pagebg,dim=0,padding=22,scroll=True,blocks=head('UP NEXT')+[b('queue',limit=16,covers=True,coverSize=44,corner=11,times=True,nowPlaying=False,tap='play',gap=10,height=320,empty='Your queue is empty')])
 return dict(id=key,name='Alya FM • '+name,padding=24,designWidth=390,maxFit=1.25,align='center',background=bg,dim=0,handle=False,header=[title],menuButton=dict(side='start',color=ink,fill='#42101935'),customise=dict(title='Alya FM',settings=[x['key'] for x in settings]),blocks=main,controls=dict(padding=24,blocks=controls),lyricsPage=lines,queuePage=queue,
 landscape=dict(background=pagebg,side=dict(share=.44,height=335,blocks=[dict(still,height=235)]),blocks=[grow,song,sp(8)],controls=dict(padding=18,blocks=controls[:4]+[controls[5]])))
players=[make('station','Last Train','A','#48152145'),make('blue','Blue Hour','B','#86203D75'),make('duet','Piano Duet','C','#97643354')]
theme=dict(corners='mochy',blur=True,coverTint=False,colors=dict(background=night,surface='#20233F',ink=ink,muted='#BEC5E4',accent=a,line='#464967',press='#604461'),controls={'switch':dict(width=50,height=28,inset=3,thumbWidth=22,thumbHeight=22,on=a,off='#525674'),'select':dict(style='popup')})
bar=dict(tabs=['home','search','library','settings'],height=60,side=16,corner=30,glass=True,fill='#D4141630',labels='selected',iconSize=23,color=muted,active=a,indicator=dict(type='pill',color='#23FFAFCD'))
mini=dict(height=64,side=16,padding=4,align='start',blocks=[info(14,muted),btn('playPause',40,night,a),btn('next',36)])
lock=dict(id='platform',name='Alya FM • Last Train',background=players[0]['background'],dim=0,padding=26,blocks=[grow,label('ALYA FM',11,a),sp(10),info(24,muted),sp(12),b('progress',color=a),b('controls',style='plain',size=58,color=ink),sp(18)])
m=dict(id='skrepka56.alya.afterhours',name='Alya FM',version='3.0.0',author='skrepka56',description='Last Train, Blue Hour and Piano Duet. A Roshidere fan look with adjustable snowfall, ribbon colors and a matching lock screen.',icon='icon.webp',banner='banner.webp',flairs=['Anime','Roshidere','Dark'],settings=settings,font=dict(regular='fonts/DMSans_400Regular.ttf',bold='fonts/DMSans_700Bold.ttf',scope='app'),theme=theme,bar=bar,mini=mini,player=players[0],players=players[1:],lockScreen=lock,appBackground=b('image',image='art/station.webp',blur=8,dim=.7,opacity=.94,screens=['home','library','search']),overlay=dict(kind='snow',amount='$snow',size=4,speed=34,wind=9,colors=['#CCFFFFFF','#99E5E7FF'],overPlayer='flakes',pile=False))
from radio import extend
extend(m)
(root/'manifest.json').write_text(json.dumps(m,indent=2,ensure_ascii=False)+'\n')
out='mochy-alya.mochyymodule.zip'
with zipfile.ZipFile(out,'w',8) as z:
 for p in sorted(root.rglob('*')):
  if p.is_file():
   entry=zipfile.ZipInfo(p.relative_to(root).as_posix(),(2026,12,30,0,0,0))
   z.writestr(entry,p.read_bytes(),compress_type=8)
with zipfile.ZipFile(out) as z:
 assert not z.testzip()
 d=json.loads(z.read('manifest.json'))
 assert len(z.namelist())<=200 and sum(i.file_size for i in z.infolist())<48*1024**2
 def check(v):
  if isinstance(v,dict):
   if 'blocks' in v:assert 0<len(v['blocks'])<=40
   for item in v.values():check(item)
  elif isinstance(v,list):
   for i in v:check(i)
  elif isinstance(v,str) and v.endswith(('.webp','.ttf')):assert z.read(v)
 check(d)
 print(z.namelist())
import base64
html=pathlib.Path('demo.template.html').read_text()
def embed(tag,path,mime):
 global html
 html=html.replace('@'+tag+'@','data:'+mime+';base64,'+base64.b64encode(pathlib.Path(path).read_bytes()).decode())
embed('studio','module/banner.webp','image/webp')
for i,k in enumerate(['station','blue','duet']):
 embed(k,'module/art/'+k+'.webp','image/webp')
 embed('song'+str(i),k+'.mp3','audio/mpeg')
for k,v in [('regular','400Regular'),('bold','700Bold')]:
 embed(k,'module/fonts/DMSans_'+v+'.ttf','font/ttf')
html=html.replace('@colors@',json.dumps(settings[0]['options'])).replace('</html>','<!--\n'+(root/'fonts/OFL.txt').read_text()+'\n--></html>')
pathlib.Path('mochy-alya.html').write_text(html)
