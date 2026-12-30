"""Alya FM page layouts and player extensions for Mochy Music."""
def extend(m):
    def block(kind, **fields):
        return {'type':kind, **fields}
    def heading(text,size=21):
        return block('heading',text=text,size=size,weight='bold')
    def item(key,label,default='true'):
        return dict(key=key,label=label,type='toggle',default=default)
    def choices(key,label,values):
        return dict(key=key,label=label,type='select',default=values[0].lower(),
                    options=[dict(label=x,value=x.lower()) for x in values])
    def tabs(setting):
        return block('tabs',key=setting['key'],items=setting['options'],corner=18,glass=True)
    def songs(source, **options):
        return block('songs',source=source,corner=11,showMenu=True,cleanDividers=True,**options)
    def page(key,title,blocks,**opts):
        return dict(id=key,title=title,side=18,topBlur=18,blocks=blocks,
            background=block('gradient',colors=['#302745','#15182F','#0C1021']),
            shelves=dict(headingSize=21,corner=16,gap=12,space=18),**opts)
    def original():
        return block('original',text='Open original screen',filled=False)
    onair=choices('dial','Home station',['Recent','Favorites','Discover'])
    shelf=choices('shelf','Library view',['Saved','Offline','Local'])
    m['settings'] += [item('studio','Alya FM home'),item('collectionView','Alya FM library'),
        item('hero','Studio illustration'),item('peek','Next track shortcut'),
        item('signal','Audio details','false'),onair,shelf]
    banner=block('image',image='banner.webp',height=136,corner=24,when='hero')
    home=page('studio_home','Alya FM',[
        heading('Alya FM',32),banner,
        block('searchBar',placeholder='Search music',corner=20,glass=True),
        tabs(onair),
        block('speedDial',columns=3,limit=6,corner=16,when='dial=recent'),
        songs('recent',limit=10,layout='list',when='dial=recent'),
        songs('liked',limit=100,layout='compact',searchable=True,when='dial=favorites'),
        block('actionButton',text='Studio settings',sheetPage='studio_controls',filled=False),
        original(),
        block('homeFeed',quickPicksRows=3,cardCorner=17,when='dial=discover')
    ],header=False,replaces=['home'],when='studio',overscroll='zoom')
    library=page('record_shelf','Your library',[
        heading('Your library',29),
        block('libraryLinks',items=['playlists','albums','artists','songs','local']),
        tabs(shelf),original(),
        block('collection',of='added',layout='grid',columns=2,when='shelf=saved'),
        songs('downloaded',limit=500,searchable=True,layout='compact',when='shelf=offline'),
        block('collection',of='songs',actions=True,when='shelf=local',**{'from':'local'})
    ],header=False,replaces=['library'],when='collectionView')
    studio=page('studio_controls','Alya FM studio',[
        banner,block('settings',title='Screens',keys=['studio','collectionView','hero']),
        block('settings',title='Player',keys=['accent','peek','line','volume','signal','disc']),
        block('settings',title='Effects',keys=['wave','flakes','snow'])
    ],inSettings=True,subtitle='Choose screens, colors and playback details')
    m['pages']=[home,library,studio]
    m['actions']=[dict(title='Alya FM studio',sheetPage='studio_controls')]
    accent='$accent|#FFB3CE'
    # Keep one full album-first player alongside the three illustration-first layouts.
    from copy import deepcopy
    p=deepcopy(m['players'][0])
    p.update(id='studio',name='Alya FM • Studio',background=[
        block('coverBlur',blur=52,dim=.48),
        block('gradient',colors=['#4D101329','#E10D1023'])])
    p['header'][0]['blocks'][0]['text']='FM   /   STUDIO'
    sleeve=block('stack',height=245,blocks=[
        block('image',image='banner.webp',height=132,corner=20,y=-46),
        block('cover',width=172,height=172,shape='circle',spin=True,spinSpeed=.35,y=28,shadow=True),
        block('shape',shape='circle',width=20,height=20,color='#101225',y=28)])
    p['blocks'][1]=sleeve
    p['landscape']['side']['blocks']=[sleeve]
    m['players'].insert(0,p)
    for player in [m['player'],*m['players']]:
        player['customise']['settings']+=['peek','signal']
        player['customise']['title']='Alya FM studio'
        player['blocks'].insert(-2,block('text',text='{codec}   {khz}   {kbps}',size=11,color=accent,when='signal'))
        strip=player['controls']['blocks']
        teaser=block('box',action='queue',corner=19,padding=10,glass=16,
            fill='#241E274A',stroke=.6,strokeColor='#38FFFFFF',when='@hasNext',blocks=[
              block('row',gap=10,blocks=[
                block('image',image='{nextCover}',width=34,height=34,corner=10),
                block('text',text='NEXT',wrap=True,size=10,spacing=.12,color=accent,weight='bold'),
                block('text',text='{next}',align='start',lines=1,size=14,color='#FFFFFF'),
                block('text',text='{nextLength}',size=11,color='#CFD4F1',wrap=True)])])
        strip.extend([block('column',when='peek',gap=0,blocks=[teaser]),block('space',size=4)])
        player['queuePage']['blocks'][-1]=block('queue',style='mochy',nowPlaying=False,header=False)
        player['queuePage']['scroll']=False
        player['tablet']=dict(side=dict(share=.45,blocks=player['landscape']['side']['blocks']),
            background=player['landscape']['background'],blocks=player['landscape']['blocks'])
        player['landscape']['controls']['blocks']=strip[:4]+[strip[5]]
    m['mini']['blocks'].insert(1,block('button',action='like',size=34,color=accent,fill='#00000000'))
    m['description']='Your school radio room. Browse recent, favorite and offline tracks, open the live queue, or play a record in Studio.'
