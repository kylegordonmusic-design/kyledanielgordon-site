import re,html
from urllib.parse import quote
s=open('live.html').read(); n=0
SKIP=('Caribbean Nights','Classical Pride')
def f(m):
    global n
    a=m.group(0); lab=html.unescape(re.search(r'aria-label="([^"]*)"',a).group(1))
    if lab.startswith(SKIP): return a
    n+=1; t=lab.split(',')[0]
    u='mailto:kylegordonmusic@gmail.com?subject='+quote('Perusal score request: '+t)+'&body='+quote(f'Concert: {lab}\nPiece(s):\nName:\nOrchestra / organization:\nPossible concert date:\n')
    return a.replace('</article>',f'<a class="perusal" href="{html.escape(u)}" aria-label="Request a perusal score: {html.escape(t)}">Request a perusal score</a></article>')
s=re.sub(r'<article class="pc".*?</article>',f,s,flags=re.S)
s=s.replace(".pc .org{",".pc .perusal{align-self:flex-start;margin-top:auto;padding:11px 16px;border:1.5px solid #1b1a17;color:#1b1a17;text-decoration:none;font-weight:600;font-size:15px;line-height:1.2}\n.pc .perusal:hover,.pc .perusal:focus-visible{background:#1b1a17;color:#f7f4ec}\n.pc .org{",1)
open('index.html','w').write(s); print(n)
