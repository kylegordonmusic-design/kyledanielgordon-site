import re,json,math,random
RN=random.Random(7)
R='/home/claude/kyledanielgordon-site/public/'
s=open(R+'live/index.html',encoding='utf8').read()
U='https://www.kyledanielgordon.com/orchestral-pops/'
T='Orchestral Pops Arranger: BBC Proms, NY Phil, SF Symphony | Kyle Daniel Gordon'
D='Orchestral pops arrangements by Kyle Daniel Gordon for the BBC Proms, New York Philharmonic, San Francisco Symphony, Detroit Symphony and NAC Orchestra, with dates, conductors and charts.'
DBP='Daniel Bartholomew‑Poyser'
c=lambda x,y,r,f,o=1:f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" opacity="{o}"/>'
r=lambda x,y,w,h,f,o=1,rx=0:f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{f}" opacity="{o}" rx="{rx}"/>'
ring=lambda x,y,q,f,w=4,o=1:f'<circle cx="{x}" cy="{y}" r="{q}" fill="none" stroke="{f}" stroke-width="{w}" opacity="{o}"/>'
path=lambda d,f,o=1:f'<path d="{d}" fill="{f}" opacity="{o}"/>'
line=lambda d,f,w=4,o=1:f'<path d="{d}" fill="none" stroke="{f}" stroke-width="{w}" stroke-linecap="round" opacity="{o}"/>'
def wave(y,a,col,o=1):
    d=f'M0 {y}'+''.join(f' q50 {-a if i%2 else a} 100 0' for i in range(4))+' V600 H0 Z'; return path(d,col,o)
def rays(x,y,n,f,R=620,o=1):
    return ''.join(path('M%g %g L%.1f %.1f L%.1f %.1f Z'%(x,y,x+R*math.cos(2*math.pi*i/n),y+R*math.sin(2*math.pi*i/n),x+R*math.cos(2*math.pi*(i+.5)/n),y+R*math.sin(2*math.pi*(i+.5)/n)),f,o) for i in range(n))
def pipes(col,base,hs,x0=40,w=22,g=7):
    return ''.join(r(x0+i*(w+g),base-h,w,h,col,1,3)+path(f'M{x0+i*(w+g)+5} {base-34} h{w-10} l-3 -14 h-{w-16} Z','#0b0b0c',.75) for i,h in enumerate(hs))
def star(x,y,R,f):
    p=[]
    for i in range(16):
        q=R if i%2==0 else R*.36; a=math.pi*i/8-math.pi/2; q=q*(1 if i%4==0 or i%2 else .62); p.append('%.1f %.1f'%(x+q*math.cos(a),y+q*math.sin(a)))
    return path('M'+' L'.join(p)+' Z',f)
A={}
A['carib']=c(200,250,92,'#ffd05a')+wave(290,34,'#f0683c')+wave(345,34,'#0f8f8a')+wave(400,34,'#075a63')
A['jolly']=r(24,72,352,5,'#f3dfae',1,2)+''.join(line(f'M{x} 74 V{y-q}','#f3dfae',2)+c(x,y,q,f)+r(x-8,y-q-9,16,12,'#f3dfae') for x,y,q,f in[(84,215,46,'#d8412f'),(196,315,62,'#f3dfae'),(318,200,54,'#2f8f62')])+line('M150 300 q46 30 92 0','#b43a2a',9)+line('M146 326 q50 32 100 0','#b43a2a',9)
hs=[120,170,95,230,150,275,190,300,210,150,255,120,180]
A['ny']=''.join(r(8+i*30,400-h,24,h+200,'#16335f' if i%2 else '#1f4a86') for i,h in enumerate(hs))+''.join(r(14+i*30+(j%2)*8,400-h+16+j*22,4,8,'#ffd98a',.95) for i,h in enumerate(hs) for j in range(int((h-10)//22)))+''.join(c(RN.randint(6,394),RN.randint(74,330),RN.choice([1.6,2.4,3.4]),'#fff',.9) for i in range(60))
A['deck']=''.join(c(44+i*52,372-i*36,23,f) for i,f in enumerate(['#d8412f','#f08a3c','#f6c945','#58a866','#2f86b8','#5b57a8','#b04a8a']))+''.join(r(0,y,400,2,'#1b1a17',.8) for y in(170,215,260,305,350))
A['bond']=pipes('#c9a24a',420,[150,190,232,270,300,322,300,270,232,190,150,120])+r(0,420,400,6,'#c9a24a')
A['marvin']=''.join(r(0,150+i*30,400,30,f) for i,f in enumerate(['#5a1230','#7d1d3a','#a53343','#cc5442','#e67c45','#f2a65a','#f7cd84','#fbe6b8']))+c(200,240,86,'#fbe6b8')+r(0,240,400,30,'#cc5442')+''.join(r(0,270+i*30,400,30,f) for i,f in enumerate(['#e67c45','#f2a65a','#f7cd84','#fbe6b8']))
A['gold']=''.join(r(20+i*52,150,48,250,'#fbf4dc',1,3) for i in range(7))+''.join(r(56+i*52,150,28,155,'#17130c',1,3) for i in(0,1,3,4,5))+c(356,110,34,'#d8412f')
A['pride']=''.join(ring(200,400,60+i*32,f,32) for i,f in enumerate(['#7a3fa0','#2f6fc0','#2f9a5e','#f6d13c','#f08a2c','#dc3a34']))
A['soulop']=path('M0 90 Q90 220 40 430 L0 430 Z','#b3123c')+path('M400 90 Q310 220 360 430 L400 430 Z','#b3123c')+path('M0 60 Q200 190 400 60 V0 H0 Z','#d31f4a')+c(200,290,78,'#ffc65c')+''.join(line(f'M{200+q} 230 V350','#5c0a26',5) for q in(-32,-11,10,31))
A['bird']=path('M86 300 Q190 150 300 212 Q262 336 86 300 Z','#f0d886')+path('M150 268 Q210 90 262 120 Q276 220 226 268 Z','#fbf4d8')+path('M296 208 l44 14 l-40 14 Z','#ee7a3a')+c(276,222,6,'#0a3226')+line('M40 380 H360','#f0d886',4)+line('M196 312 V378 M222 306 V378','#f0d886',4)
A['love']=c(150,240,104,'#f2465a')+c(250,240,104,'#ffb3a6',.88)+c(200,326,72,'#8c1030',.86)
A['detroit']=star(200,235,130,'#ffe2a0')+star(78,130,34,'#fff')+star(330,150,42,'#fff')+star(320,360,30,'#fff')+star(86,365,40,'#fff')
A['gospel']=rays(200,330,18,'#f3b63c')+r(0,0,400,66,'#5a1f7a')+c(200,330,86,'#fff0c4')+c(200,330,58,'#5a1f7a')
A['soulrev']=''.join(ring(200,262,q,f,17) for q,f in[(168,'#f0a02c'),(142,'#e2562c'),(116,'#a32a24'),(90,'#f0a02c'),(64,'#e2562c')])+c(200,262,46,'#fbe3b0')+c(200,262,9,'#2a0f0a')
A['thorgy']=''.join(line('M-20 %d '%(150+i*52)+' '.join('L%d %d'%(30+j*50,150+i*52+(-38 if j%2==0 else 0)) for j in range(9)),f,17) for i,f in enumerate(['#ff4f9a','#f6e13c','#38d6c0','#ff7d3a','#fbf8f2']))
A['pan']=c(200,262,150,'#dfe6ea')+c(200,262,138,'#b8c6ce')+''.join(f'<ellipse cx="{200+98*math.cos(a):.0f}" cy="{262+98*math.sin(a):.0f}" rx="33" ry="25" fill="#eef3f5" stroke="#6d828e" stroke-width="3" transform="rotate({math.degrees(a)+90:.0f} {200+98*math.cos(a):.0f} {262+98*math.sin(a):.0f})"/>' for a in[i*math.pi/4 for i in range(8)])+''.join(ring(200+36*math.cos(a),262+36*math.sin(a),17,'#6d828e',3) for a in[i*math.pi*2/3 for i in range(3)])
# art,bg,ink,poster title,poster top,poster date,orchestra,conductor,date long,iso start,venue,role,charts,organ,link,link text
C=[
('carib','#06343c','#fff3d2','Caribbean Nights','NAC Orchestra','25–27 Feb 2027','National Arts Centre Orchestra',DBP,'25–27 February 2027','2027-02-25','Southam Hall, Ottawa','Arranger','Murderer · Ragga Ragga · Tiney Winey · Reggae Soul',0,'https://nac-cna.ca/en/event/40709','NAC event page','Coming up'),
('jolly','#0d3a2a','#fbf1d6','Holly Jolly Pops','San Francisco Symphony','23 Dec 2026','San Francisco Symphony &amp; Chorus','Enrico Lopez‑Yañez','23 December 2026','2026-12-23','Davies Symphony Hall','Arranger','Hark! The Herald Angels Sing, for chorus and orchestra',0,'https://www.broadwayworld.com/bwwclassical/article/Bernadette-Peters-Orville-Peck-Pink-Martini-And-More-Set-For-San-Francisco-Symphony-Holiday-Season-20261026','Concert details',''),
('ny','#0a1a36','#fff6df','Sounds of the Season','New York Philharmonic','11–12 Dec 2026','New York Philharmonic',DBP,'11–12 December 2026','2026-12-11','David Geffen Hall, Lincoln Center','Arranger','This Christmas · Feliz Navidad · I Saw Three Ships, with Alita Moses. Fairytale of New York, with the Gardiner Brothers',0,'https://www.broadwayworld.com/article/New-York-Philharmonic-to-Present-HANDELS-MESSIAH-SOUNDS-OF-THE-SEASON-and-HARRY-POTTER-Holiday-Concerts-20261117','Concert details',''),
('deck','#f6ead0','#1b1a17','Deck the Hall','San Francisco Symphony','6 Dec 2026','San Francisco Symphony',DBP,'6 December 2026','2026-12-06','Davies Symphony Hall','Arranger','Do‑Re‑Mi',0,'https://www.sfsymphony.org/Buy-Tickets/2026-27/Deck-The-Hall','SF Symphony event page',''),
('gold','#e8b32a','#17130c','Jeff Goldblum &amp; The Mildred Snitzer Orchestra','Night Blooms Tour','May–Oct 2026','The Metropolitan Orchestra (Sydney), The Heritage Orchestra (London), and the San Diego, Pittsburgh, St. Louis, Seattle, Colorado and Oregon symphonies','Sarah‑Grace Williams (Sydney), Bryan Carter (London), Stuart Chafetz (San Diego)','4 May – 15 October 2026','2026-05-04','Sydney Opera House, Royal Albert Hall, The Rady Shell, Heinz Hall, Powell Hall, Benaroya Hall, Boettcher Concert Hall, Arlene Schnitzer Concert Hall','Arranger','What’d I Say',0,'https://www.theupcoming.co.uk/2026/07/01/jeff-goldblum-the-mildred-snitzer-orchestra-at-the-royal-albert-hall-live-review/','Royal Albert Hall review',''),
('bond','#0b0b0c','#f4e3b4','Bond and Beyond','BBC Proms','25 Aug 2026','BBC Concert Orchestra',DBP,'25 August 2026','2026-08-25','Royal Albert Hall, London','Arranger, organist','Spectre · Casino Royale · On Her Majesty’s Secret Service · The Avengers · The Man from U.N.C.L.E.','Kyle played the Royal Albert Hall organ on Radiohead’s “Spectre”','https://www.instagram.com/kylegordonmusic/reel/Dejq7epTaDR/','Watch “Spectre” from the organ',''),
('marvin','#3a0a22','#fbe6b8','Marvin Gaye: Prince of Soul','BBC Proms','14 Aug 2026','BBC Concert Orchestra','Edwin Outwater','14 August 2026','2026-08-14','Royal Albert Hall, London','Arranger','After the Dance · Here, My Dear · My Mistake (Was to Love You)',0,'','',''),
('soulop','#5c0a26','#ffe9c2','The Soul of Opera','The Grange Festival','2–3 Jul 2026','Welsh National Opera Orchestra',DBP,'2–3 July 2026','2026-07-02','The Grange, Hampshire','Arranger','Oh Happy Day · Give Me Jesus · My Soul’s Been Anchored in the Lord · Ma rendi pur contento',0,'https://thegrangefestival.co.uk/productions/the-soul-of-opera/','Grange Festival page',''),
('pride','#141125','#fbf8f2','Classical Pride','London Symphony Orchestra','14 Jun 2026','London Symphony Orchestra','Oliver Zeffman','14 June 2026','2026-06-14','Barbican Hall, London','Arranger','Rosalía’s “Berghain”, the encore, with choirs',0,'https://www.musicomh.com/classical/reviews-classical/classical-pride-lso-review-purpose-undeniable-programming-uneven','musicOMH review',''),
('bird','#0a3226','#fbf4d8','The Little Bird','San Francisco Symphony','25 Apr 2026','San Francisco Symphony',DBP,'25 April 2026','2026-04-25','Teen Night, Davies Symphony Hall','Composer','The Little Bird, San Francisco Symphony commission and world premiere',0,'https://www.encoreplus.app/all/teen-night-april-2026-sfs/','Concert program',''),
('love','#f7d9c8','#5a0a20','Music of the Heart','San Francisco Symphony','14 Feb 2026','San Francisco Symphony',DBP,'14 February 2026','2026-02-14','Music for Families, Davies Symphony Hall','Composer','L Is for Love, the concert opener',0,'https://www.encoreplus.app/sfsymphony/music-of-the-heart-2026-sfs/','Concert program',''),
('detroit','#23407a','#fff6df','Home for the Holidays','Detroit Symphony Orchestra','12–14 Dec 2025','Detroit Symphony Orchestra',DBP,'12–14 December 2025','2025-12-12','Orchestra Hall, Detroit','Arranger','This Christmas, with Alita Moses',0,'https://www.dso.org/watch-listen-and-connect/newsroom-2/dso-black-friday-and-holiday-specials','DSO announcement',''),
('gospel','#5a1f7a','#fff0c4','Gospel Christmas','BBC Radio 3','3 Dec 2025','BBC Concert Orchestra',DBP,'3 December 2025','2025-12-03','Watford Colosseum, for Friday Night Is Music Night','Arranger','Eight charts, including O Come All Ye Faithful, Joy to the World, Abide With Me and Great I Am',0,'https://englishcathedrals.co.uk/latest-news/bbc-announce-christmas-line-up/','BBC Christmas line‑up',''),
('soulrev','#2a0f0a','#fbe3b0','Soul Revolution','BBC Proms','3 Aug 2025','BBC Concert Orchestra',DBP,'3 August 2025','2025-08-03','Royal Albert Hall, London','Lead orchestrator and arranger, composer of the finale, organist','Say It Loud · Think · War · A Change Is Gonna Come · Oh Happy Day and more','Kyle played the Royal Albert Hall organ','https://www.instagram.com/kylegordonmusic/reel/DM7t0RKo_Ne/','Watch the finale',''),
('thorgy','#1a1030','#fbf8f2','Thorgy Thor &amp; the Thorchestra','Milwaukee Symphony','21 Jun 2025','Milwaukee Symphony Orchestra',DBP,'21 June 2025','2025-06-21','Milwaukee','Composer, arranger','Golden Age Overture · L Is for Love · La Vie en Rose / Non, je ne regrette rien',0,'https://issuu.com/milwaukeesymphony/docs/thorgy_thor_the_thorchestra','Concert program',''),
('pan','#0b4fa0','#fff3b8','Steelpan Symphony','NAC Orchestra','27 Feb–1 Mar 2025','National Arts Centre Orchestra',DBP,'27 February – 1 March 2025','2025-02-27','Southam Hall, Ottawa','Arranger','Calypso Queen · Hookin’ Meh · Trinidad, the Land of Calypso, with Pan Fantasy',0,'https://nac-cna.ca/en/event/36073','NAC event page',''),
]
mono="font-family: 'DM Mono', ui-monospace, monospace; text-transform: uppercase; letter-spacing: 0.04em;"
css='''<style>
.popgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(280px,100%),1fr));gap:56px 24px}
.pc{display:flex;flex-direction:column;gap:18px}
.poster{position:relative;aspect-ratio:2/3;overflow:hidden;container-type:inline-size;box-shadow:0 1px 0 rgba(27,26,23,.25),0 18px 34px -22px rgba(27,26,23,.65)}
.poster svg.art{position:absolute;left:0;top:0;width:100%;height:100%;display:block}
.poster .top{position:absolute;left:6%;right:6%;top:4.2%;display:flex;justify-content:space-between;gap:12px;font-family:'DM Mono',ui-monospace,monospace;text-transform:uppercase;letter-spacing:.03em;font-size:clamp(10px,3.5cqw,14px);line-height:1.3}
.poster .top span:last-child{text-align:right;white-space:nowrap}
.poster .foot{position:absolute;left:0;right:0;bottom:0;padding:7% 6% 5%}
.poster h3{margin:0;font-family:'Archivo','Arial Narrow',sans-serif;font-stretch:62%;font-weight:800;text-transform:uppercase;font-size:17.5cqw;line-height:.86;letter-spacing:-.01em}
.poster h3.l{font-size:13.6cqw;line-height:.88}
.pc dl{margin:0;display:grid;grid-template-columns:86px 1fr;gap:5px 12px;font-size:15px;line-height:1.4}
.pc dt{font-family:'DM Mono',ui-monospace,monospace;text-transform:uppercase;letter-spacing:.04em;font-size:11px;line-height:21px;color:#625d55}
.pc dd{margin:0}
.pc .org{grid-column:1/-1;display:flex;gap:9px;align-items:flex-start;margin:0 0 3px;font-weight:600;font-size:15px;line-height:1.35}
.pc .org svg{flex:none;margin-top:2px}
</style>
'''
TOUR=[('4–5 May','2026-05-04','Sydney Opera House','The Metropolitan Orchestra, Sarah‑Grace Williams'),('30 June','2026-06-30','Royal Albert Hall, London','The Heritage Orchestra, Bryan Carter'),('23 August','2026-08-23','The Rady Shell, San Diego','San Diego Symphony, Stuart Chafetz'),('6 October','2026-10-06','Heinz Hall','Pittsburgh Symphony Orchestra'),('9 October','2026-10-09','Powell Hall','St. Louis Symphony Orchestra'),('11 October','2026-10-11','Benaroya Hall','Seattle Symphony'),('13 October','2026-10-13','Boettcher Concert Hall, Denver','Colorado Symphony'),('15 October','2026-10-15','Arlene Schnitzer Concert Hall, Portland','Oregon Symphony')]
def card(x):
    a,bg,ink,t,top,pd,orch,cond,date,iso,ven,role,ch,organ,link,lt,flag=x
    n=len(re.sub('&amp;','&',t)); big=max(len(w) for w in t.split())
    cl=' class="l"' if n>24 or big>9 else ''
    o=f'<p class="org"><svg aria-hidden="true" width="17" height="17" viewBox="0 0 17 17"><path fill="currentColor" d="M1 7h2v9H1zM5 4h2v12H5zM9 1h2v15H9zM13 5h2v11h-2z"/></svg><span>{organ}</span></p>' if organ else ''
    dl=f'<dl>{o}<dt>Orchestra</dt><dd>{orch}</dd><dt>Conductor</dt><dd>{cond}</dd><dt>Date</dt><dd>{(flag+", ") if flag else ""}<time datetime="{iso}">{date}</time></dd><dt>Venue</dt><dd>{ven}</dd><dt>Kyle</dt><dd>{role}</dd><dt>Music</dt><dd>{ch}</dd></dl>'
    if a=='gold': dl='<dl><dt>Kyle</dt><dd>Arranger</dd><dt>Music</dt><dd>What’d I Say</dd><dt>2026</dt><dd>Orchestral dates</dd>'+''.join(f'<dt><time datetime="{i}">{d}</time></dt><dd>{v}<br/><span style="color:#625d55">{o}</span></dd>' for d,i,v,o in TOUR)+'</dl>'; orch='orchestral tour'
    lk=f'<a class="cl" href="{link}" rel="noopener" target="_blank" style="{mono} font-size: 12px; padding: 6px 0; align-self: flex-start">{lt}</a>' if link else ''
    return f'<article class="pc" aria-label="{t}, {orch}"><div class="poster" style="background:{bg};color:{ink}"><svg class="art" aria-hidden="true" viewBox="0 0 400 600" preserveAspectRatio="xMidYMid slice">{A[a]}</svg><div class="top"><span>{top}</span><span>{pd}</span></div><div class="foot" style="background:{bg}"><h3{cl}>{t}</h3></div><span class="grain" style="opacity:.3"></span></div>{dl}{lk}</article>'
lead=s.index('<section aria-label="Concerts"'); rev=s.index('<section aria-label="Reviews"')
sec=s[lead:rev]; hd=sec[:sec.index('<div style="display: grid;')]
hd=hd.replace('aria-label="Concerts"','aria-label="Concerts and posters"').replace('Concerts &amp; talks','Concerts')
grid='<div class="popgrid">'+''.join(card(x) for x in C)+'</div>\n<p style="margin: 34px 0 0; font-size: 14px; color: #625d55; max-width: 66ch">The posters were designed for this page. They are not the orchestras’ own artwork.</p>\n</section>\n'
s=s[:lead]+hd+grid+s[rev:]
s=s.replace('</head>',css+'</head>',1)
s=s.replace('aria-current="page" class="cl" href="/live/"','class="cl" href="/live/"').replace('Home</a> / Live</span>','Home</a> / Orchestral pops</span>')
i=s.index('<h1'); j=s.index('</header>',i)
s=s[:i]+f'''<h1 style="margin: 0; display: flex; flex-direction: column; gap: 6px"><span style="{mono} font-size: 14px; font-weight: 400">Arrangements by Kyle Daniel Gordon</span><span style="font-family: 'Archivo', 'Arial Narrow', sans-serif; font-stretch: 62%; font-weight: 800; text-transform: uppercase; font-size: clamp(64px, 11vw, 176px); line-height: 0.86; letter-spacing: -0.01em">Orchestral pops</span></h1>
<p style="margin: 0; font-size: 19px; line-height: 1.5; max-width: 62ch">Soul, gospel, film themes, calypso and Christmas, arranged for full orchestra. These are the concerts from 2025 to 2027: who played, who conducted, and what Kyle wrote for them. On two of the BBC Proms he also played the Royal Albert Hall organ.</p>
</div>
'''+s[j:]
k=s.index('<section aria-label="Next"'); e=s.index('</main>',k)
s=s[:k]+f'''<section aria-label="Next" style="position: relative; max-width: 1392px; margin: 0 auto; padding-left: 24px; padding-right: 24px; box-sizing: border-box; margin-top: 140px">
<div style="display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 18px 40px; border-top: 1px solid #1b1a17; padding-top: 22px">
<span style="font-size: 17px; max-width: 44ch">Planning a pops program? Kyle writes new arrangements for orchestras and their guest artists.</span>
<a class="cl" href="/work-with-kyle/" style="font-family: 'Archivo', 'Arial Narrow', sans-serif; font-stretch: 62%; font-weight: 800; text-transform: uppercase; font-size: clamp(34px, 5vw, 64px); line-height: 1">Work with Kyle</a>
</div></section>
'''+s[e:]
oT=re.search('<title>(.*?)</title>',s)[1]; oD=re.search('<meta content="([^"]*)" name="description"',s)[1]
s=s.replace(oT,T).replace(oD,D).replace('https://www.kyledanielgordon.com/live/',U)
m=re.search(r'(<script type="application/ld\+json">)(.*?)(</script>)',s,re.S); g=json.loads(m[2])
un=lambda t:re.sub('&amp;','&',t).replace('‑','-')
g['@graph']=[n for n in g['@graph'] if n['@type']=='Person']+[{'@type':'CollectionPage','@id':U+'#page','url':U,'name':T,'description':D,'about':{'@id':'https://www.kyledanielgordon.com/#kyle'},'mainEntity':{'@type':'ItemList','itemListElement':[{'@type':'ListItem','position':n+1,'item':{'@type':'MusicEvent','name':un(x[3]),'startDate':x[9],'location':{'@type':'Place','name':un(x[10]) if x[0]!='gold' else 'Sydney Opera House','address':un(x[10]) if x[0]!='gold' else 'Sydney, Australia'},'performer':[{'@type':'PerformingGroup','name':un(x[6]) if x[0]!='gold' else un(x[3])}]+([{'@type':'Person','name':un(x[7])}] if x[0]!='gold' else []),'contributor':{'@id':'https://www.kyledanielgordon.com/#kyle'}}} for n,x in enumerate(C)]}},
{'@type':'BreadcrumbList','itemListElement':[{'@type':'ListItem','position':1,'name':'Home','item':'https://www.kyledanielgordon.com/'},{'@type':'ListItem','position':2,'name':'Orchestral pops','item':U}]}]
s=s[:m.start(2)]+'\n'+json.dumps(g,ensure_ascii=False,indent=1)+'\n'+s[m.end(2):]
assert 'holiday-library' not in s and '/library/' not in s
open('index.html','w',encoding='utf8').write(s); print(len(C),len(s))
