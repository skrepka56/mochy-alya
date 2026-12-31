"""Reproduce the two 4.0.1 test builds from the bundled 4.0.0 base."""
import json,zipfile
from pathlib import Path
from io import BytesIO
with zipfile.ZipFile('mochy-alya-source.zip') as source, zipfile.ZipFile(BytesIO(source.read('base.zip'))) as base:
 for f in base.namelist():
  if '..' in Path(f).parts or Path(f).is_absolute():raise ValueError(f)
 base.extractall('mod')
def walk(xs):
 for b in xs:
  yield b
  yield from walk(b.get('blocks',[]))
for gold in (False,True):
 m=json.load(open('mod/manifest.json'))
 other=m.pop('players')[0]
 if gold:m['player']=other
 p=m['player']
 key=p['id']
 name=p['name']
 m.update(id='skrepka56.alya.'+key,name='Alya FM · '+name,version='4.0.1',description='Single-style test build with inline track details and playback controls.',look={'playerStyle':'MODULE'},flairs=['Anime','Roshidere'])
 bg,fg,sub,accent,card,line=('#301829','#FFF9F6','#F1D7DE','#FFBA9E','#EC371F32','#684254') if gold else ('#FCF6F0','#180F13','#685054','#B60720','#F9FFF9F3','#E7C9C4')
 p.pop('header',None)
 p['menuButton'].update(fill=bg,color=accent)
 for prop in ('queuePage','lyricsPage'):p.pop(prop,None)
 deck=p.pop('controls')['blocks']
 if gold:
  panel=deck[0]
  panel.update(fill='#DB391E32',padding=12)
  meta=panel['blocks'].pop(0)
  p['blocks']+=[dict(type='box',padding=12,corner=18,fill='#DA381E32',blocks=[meta]),*deck]
 else:
  p['blocks']+=deck
 for b in walk(p['blocks']):
  if b['type']=='title':b.update(size=23,lines=2)
  if b['type']=='cover':b.update(width=68,height=68)
 for mode in ['landscape','tablet']:
  w=p[mode]
  w['blocks']+=w.pop('controls')['blocks']
 m.pop('appBackground')
 m.pop('lockScreen')
 m['font']['bold']='fonts/DMSans_700Bold.ttf'
 m['theme'].update(coverTint=False,colors=dict(background=bg,surface=('#452338' if gold else '#FFFDF9'),ink=fg,muted=sub,accent=accent,line=line,press=line))
 m['theme']['controls']['switch'].update(on=accent,off=sub)
 m['bar'].update(material='solid',glass=False,fill=bg,color=sub,active=accent,indicator=dict(type='pill',color='#23'+accent[1:]),tabs=['home','search',dict(action='openPlayer',label='Player',icon='play',fill=accent,color=bg),'library','settings'])
 for b in walk(m['mini']['blocks']):
  if b.get('action')=='playPause':b.update(color=bg,fill=accent)
  elif b.get('action')=='like':b.update(color=accent)
  elif b['type'] in ('title','artist','button'):b['color']='inkSoft' if b['type']=='artist' else 'ink'
 m['settings']=[s for s in m['settings'] if s['key'] not in ['accent','hero']]
 h,l,s=m['pages']
 for page in m['pages']:
  page.update(background=dict(type='color',color=bg),topBlur=0,side=14)
 s.update(subtitle='Home and library',blocks=[dict(type='settings',title='Screens',keys=['studio','collectionView'])])
 h.update(background=p['background'],title=name)
 def cardblock(xs):
  return dict(type='card',color=card,corner=22,padding=14,blocks=xs)
 items=[b for b in h['blocks'] if b['type'] in ('tabs','songs','homeFeed')]
 items[0]['glass']=False
 h['blocks']=[dict(type='space',size=120) for i in range(3)]+[cardblock([dict(type='nowPlaying',showControls=True,showLyrics=False),*items]),dict(type='space',size=110)]
 l['blocks'].append(dict(type='space',size=110))
 fn=name.replace(' ','')+'-4.0.1.mochyymodule.zip'
 with zipfile.ZipFile(fn,'w',zipfile.ZIP_DEFLATED) as z:
  for f in sorted(Path('mod').rglob('*')):
   if f.is_file() and f.name!='manifest.json' and str(f.relative_to('mod')) in base.namelist():z.write(f,str(f.relative_to('mod')))
  z.writestr('manifest.json',json.dumps(m,ensure_ascii=False,indent=2))
 with zipfile.ZipFile(fn) as z:
  assert z.testzip() is None
  data=json.loads(z.read('manifest.json'));player=data['player']
  for layout in [player,player['landscape'],player['tablet']]:
   blocks=list(walk(layout['blocks']))
   types={b['type'] for b in blocks}
   assert {'cover','title','artist','progress'}<=types and 'controls' not in layout
   assert 'controls' in types or {'previous','playPause','next'}<={b.get('action') for b in blocks}
   for b in blocks:
    for k in ('image','imageOn'):
     if k in b:assert b[k] in z.namelist()
  print(fn,'OK')
