"""Build both Mochy player layouts from the v3 app theme."""
from pathlib import Path
from zipfile import ZipFile,ZipInfo,ZIP_DEFLATED
import json,base64
root=Path('module')
m=json.loads(Path('base/v3.json').read_text())
clear='#00000000'
red='#C1091C'
peach='#FFBA9E'
paper='#FCF6F0'
white='#FFF9F6'
black='#100E10'
def b(kind,**attrs):return dict(type=kind,**attrs)
def gap(n):return b('space',size=n)
spring=b('space',grow=True)
def row(*xs,space=0):return b('row',blocks=list(xs),gap=space)
def stack(h,*xs):return b('stack',height=h,blocks=list(xs),align='center')
def icon(code):return 'ui/'+code+'.png'
def pic(code,size,**attrs):return b('image',image=icon(code),width=size,height=size,corner=0,fit='fit',**attrs)
def button(action,size,color,asset=None,on=None,fill=clear):
    v=b('button',action=action,color=color,fill=fill,size=size)
    if asset:v['image']=icon(asset)
    if on:v['imageOn']=icon(on)
    return v
def label(text,size,color,**fields):return b('text',text=text,color=color,size=size,**fields)
def lyric_area():
    # The three fields are populated by Mochy's live lyric clock.
    return [b('box',padding=9,gap=8,corner=0,fill=clear,action='lyrics',when='@lyrics',blocks=[
        label('{prevLine}',16,'#CCEBD4D9',align='start',lines=1),
        label('{line}',29,white,align='start',lines=2,weight='bold',spacing=-.025),
        label('{nextLine}',16,'#CCEBD4D9',align='start',lines=1)])]
def tabs():
    def tab(key,title):
        return b('box',direction='row',gap=8,fill=clear,padding=0,corner=10,height=44,action=key,
            blocks=[spring,pic('b'+key,18),label(title,15,black,wrap=True,weight='semibold'),spring])
    return [gap(18),b('shape',height=1,color=black),row(tab('lyrics','Lyrics'),b('shape',width=1,height=20,color='#80504040'),tab('queue','Queue'))]
def layout(gold):
    name='Golden Hour' if gold else 'Red Ribbon'
    key='gold' if gold else 'ribbon'
    accent=peach if gold else red
    ink=white if gold else black
    sub='#F6DFE4' if gold else '#24191A'
    prefix='w' if gold else 'b'
    active='g' if gold else 'r'
    margin=14 if gold else 20
    pad=16 if gold else 0
    side=72 if gold else 84
    art='art/'+key+'.webp'
    meta=row(b('cover',width=side,height=side,corner=8,shape='rounded'),
             b('column',gap=2,blocks=[
                 b('title',size=23 if gold else 30,align='start',weight='bold',lines=1,color=ink,spacing=-.045),
                 b('artist',size=16 if gold else 18,align='start',weight='normal',lines=1,color=sub)]),
             button('like',44,accent,None,active+'like'),space=12)
    # 390dp design width, 40dp per timestamp. The marker travels exactly the seek rail.
    radius=(390-2*(margin+pad)-80)/2-1.5
    motion=dict(clock='progress',run='always',easing='linear',keyframes={'from':{'x':-radius},'to':{'x':radius}})
    marker=b('shape',shape='circle',width=13,height=13,color=accent,animate=motion) if gold else pic('rbow',25,animate=motion)
    rail=stack(30,b('progress',style='line',times=False,seek=True,color=accent,track='#65FFFFFF' if gold else '#E2BFC5'),marker)
    def clock(show):
        return b('box',width=40,padding=0,gap=0,fill=clear,corner=0,blocks=[
            b('time',show=show,size=12,color=ink,align='start' if show=='elapsed' else 'end')])
    time=row(clock('elapsed'),rail,clock('length'))
    primary=button('playPause',60 if gold else 56,'#502235' if gold else white,'dplay' if gold else 'wplay','dpause' if gold else 'wpause',accent)
    if not gold:
        primary=b('box',width=86,corner=30,padding=0,gap=0,fill=red,blocks=[primary])
    def keybtn(action):
        return button(action,46,ink,prefix+action,active+action if action in ['repeat','shuffle'] else None)
    transport=row(keybtn('shuffle'),spring,keybtn('previous'),spring,primary,spring,keybtn('next'),spring,keybtn('repeat'))
    deck=[meta,gap(10 if gold else 15),time,gap(9 if gold else 14),transport]
    if gold:
        deck=[b('box',padding=pad,corner=23,glass=24,colors=['#945D384A','#913D293A'],stroke=1,strokeColor='#60F7DEE6',gap=0,blocks=deck),gap(12)]
    else:deck+=tabs()
    menuInk=white if gold else red
    code='w' if gold else 'r'
    header=[label('Alya FM',22,menuInk,weight='bold',align='center',x=-5),button('otherMenu',38,menuInk,code+'more')]
    bg=b('image',image=art)
    fill='#301829' if gold else paper
    pager=dict(background=b('color',color=fill),padding=22,dim=0)
    qp=dict(**pager,blocks=[label('Queue',24,ink,weight='bold',align='start'),gap(12),b('queue',style='mochy',nowPlaying=False)])
    lp=dict(**pager,blocks=[b('lyrics',style='flow',height=360,align='start',size=22,active=accent,color=ink,seek=True,linesAbove=2,pastOpacity=.5,nextOpacity=.7,edgeFade=True,gap=14,translation=True,sweep=True)])
    # Side layouts keep the portrait out of the transport panel.
    wide=dict(background=b('color',color=fill),side=dict(share=.44,blocks=[b('image',image=art,fit='fit',corner=16,height=300)]),
              blocks=[spring,meta,gap(6)],controls=dict(padding=16,blocks=[b('progress',style='line',color=accent,track='#70838190',times=False,seek=True),b('controls',style='plain',size=52,color=ink)]))
    return dict(id=key,name=name,designWidth=390,maxFit=1.45,background=bg,dim=0,padding=margin,align='center',handle=False,
        menuButton=dict(side='start',image=icon(code+'down'),imageScale=.54,size=38,color=menuInk,fill=clear,turn=False),
        header=header,blocks=[spring]+(lyric_area()+[gap(16)] if gold else [gap(1)]),
        controls=dict(padding=margin,blocks=deck),lyricsPage=lp,queuePage=qp,landscape=wide,tablet=wide)
m.update(version='4.0.0',description='Red Ribbon with Alya and Golden Hour with Masha. Two player styles, live lyrics, album art and playback controls.',player=layout(False),players=[layout(True)])
m['font']={'regular':'fonts/DMSans_400Regular.ttf','bold':'fonts/DMSans_700Bold_Italic.ttf'}
m['appBackground']['image']='art/gold.webp'
m['lockScreen'].update(id='gold',name='Golden Hour',background=[b('image',image='art/gold.webp'),b('color',color='#49210920')])
m.pop('overlay',None)
m['settings']=[s for s in m['settings'] if s['key'] in ('accent','studio','collectionView','hero','dial','shelf')]
m['pages'][2]['blocks']=m['pages'][2]['blocks'][:2]+[b('setting',key='accent')]
m['pages'][2]['subtitle']='Home, library and accent color'
m['pages'][2]['blocks'][1]['keys']=['studio','collectionView','hero']
(root/'manifest.json').write_text(json.dumps(m,indent=2,ensure_ascii=False)+'\n')
Path('manifest.json').write_bytes((root/'manifest.json').read_bytes())
out='mochy-alya.mochyymodule.zip'
with ZipFile(out,'w') as z:
    for path in sorted(root.rglob('*')):
        if path.is_file():
            z.writestr(ZipInfo(path.relative_to(root).as_posix(),(2026,12,31,0,0,0)),path.read_bytes(),compress_type=ZIP_DEFLATED)
with ZipFile(out) as z:
    assert z.testzip() is None
    def check(v,depth=0):
        if isinstance(v,dict):
            if 'blocks' in v:
                assert len(v['blocks'])<=40 and depth<4,(depth,v['type'])
            for k,x in v.items():check(x,depth+1 if k=='blocks' and 'type' in v else depth)
        elif isinstance(v,list):
            for x in v:check(x,depth)
        elif isinstance(v,str) and v.endswith(('.ttf','.png','.webp')):assert z.read(v)
    check(m)
    print('ZIP OK',len(z.namelist()),'files')
