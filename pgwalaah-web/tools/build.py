# PG WALAAH - website builder (sirf Python chahiye, koi extra install nahi)
# Chalane ka tarika:  python tools/build.py   (ya  python3 tools/build.py)
# Ye data/pgs.json aur data/gallery.json padhkar index.html bana deta hai.
import json,os,re,html
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def P(*a):return os.path.join(ROOT,*a)
WARN=[]
def find_img(folder,name):
    for ext in ('jpg','jpeg','png','webp'):
        if os.path.exists(P(folder,f'{name}.{ext}')):return f'{folder}/{name}.{ext}'
    return None
PGJ=json.load(open(P('data','pgs.json'),encoding='utf-8'))
PGJ=sorted(PGJ,key=lambda x:(x.get('status')=='soon',int(x['sector'])))
live=[x for x in PGJ if x.get('status')!='soon']
secs=sorted(set(x['sector'] for x in PGJ),key=int);lsecs=sorted(set(x['sector'] for x in live),key=int)
def jn(a):return a[0] if len(a)==1 else ', '.join(a[:-1])+' and '+a[-1]
names=jn(lsecs);locs=''
opts=''.join(f'<option>Sector {s}'+('' if s in lsecs else ' (opening soon)')+'</option>' for s in secs)
flist=''.join(f'<p>PG in Sector {s}, Noida</p>' for s in lsecs)+''.join(f'<p>Sector {s} (coming soon)</p>' for s in secs if s not in lsecs)
from urllib.parse import quote
FACG=[{'g':'In your room','i':['Air conditioning','Comfortable bed and mattress','Personal wardrobe','Study / work desk','Attached bathroom','24/7 hot water','Balcony','Daily room cleaning']},{'g':'Food and shared spaces','i':['Daily meals','Fully equipped kitchen','Dining area','Refrigerator (common use)','RO drinking water','Washing machine (common use)']},{'g':'Building and comfort','i':['High-speed Wi-Fi','Power backup','Regular housekeeping','Lift / elevator','Parking (select properties)','Common lounge area']},{'g':'Safety and security','i':['24/7 CCTV surveillance','Fire safety system','Secure entry system']}]
CARDIMG=['1000112665','1000112671','1000112677','1000112679','1000112680','1000112676','1000112670','1000112678']
PROPS=[]
for d in PGJ:
    a=d['address'];q=quote(a);soon=d.get('status')=='soon'
    PROPS.append({'id':d['id'],'sector':d['sector'],'base':d['name'],'label':d.get('label'),'name':f"{d['name']} ({d['label']})" if d.get('label') else d['name'],'status':'soon' if soon else 'live','type':'Coming soon' if soon else d.get('type','Co-living'),'address':a,'addrLabel':a,'hasLoc':True,'view':d.get('mapsUrl') or 'https://www.google.com/maps/search/?api=1&query='+q,'lat':d.get('lat'),'lng':d.get('lng'),'eq':(f"{d['lat']},{d['lng']}" if d.get('lat') else a),'dir':'https://www.google.com/maps/dir/?api=1&destination='+(f"{d['lat']},{d['lng']}" if d.get('lat') else quote(d.get('dirQuery') or a)),'dirq':a,'price':(f"₹{d['price']:,}" if d.get('price') else None),'pnote':'Starting price for this PG. Final rate depends on room type and sharing. Rent, deposit and extra charges are confirmed before you pay.','sharing':['Single sharing','Double sharing','Triple sharing'],'snote':'Availability differs by building. Our team confirms what is open for your dates.','fac':FACG,'anote':'Parking is available at select properties. Our team confirms facilities and parking for this building.','rules':['Deposit, notice period and refund terms are shared in writing before you book.','House rules and visitor policy are shared before you join.','Documents are requested only at the time of joining.'],'opening':d.get('opening') or '','folder':d.get('folder',d['id'])})
for p in PROPS:
    f='images/properties/'+p['folder']
    if p['status']=='live':
        c=find_img(f,'cover')
        if not c:WARN.append(f'{p["name"]}: {f}/cover.jpg nahi mili (placeholder lagega)');c='images/site/placeholder.jpg'
        p['cover']=c;p['photos']=[x for x in (find_img(f,f'photo-{n}') for n in range(1,9)) if x] or [c]
        if len(p['photos'])<3:WARN.append(f'{p["name"]}: sirf {len(p["photos"])} photo mili, 3-5 daalna better hai')
    else:p['cover']=None;p['photos']=[]
_v=[p['view'] for p in PROPS];_d=[k for k in set(_v) if _v.count(k)>1]
if _d:print('NOTE: shared map link between PGs:',_d)
_a={"@type":"PostalAddress","addressLocality":"Noida","addressRegion":"Uttar Pradesh","addressCountry":"IN"}
_g=[{"@type":"LodgingBusiness","@id":"https://pgwalaah.com/#org","name":"PG WALAAH","telephone":"+917895018667","email":"info@pgwalaah.com","url":"https://pgwalaah.com","address":dict(_a,streetAddress="BH 118, Sector 70",postalCode="201301"),"areaServed":[f"Noida Sector {s}" for s in lsecs]}]
for p in PROPS:
    if p['status']=='soon':continue
    e={"@type":"LodgingBusiness","name":p['name'],"parentOrganization":{"@id":"https://pgwalaah.com/#org"},"telephone":"+917895018667","address":dict(_a,streetAddress=p['address'].split(', Noida')[0],postalCode=(re.search(r'\d{6}',p['address']) or re.search('(.*)',''.join(['201301']))).group(0)),"hasMap":p['view']}
    if p['lat']:e['geo']={'@type':'GeoCoordinates','latitude':p['lat'],'longitude':p['lng']}
    _g.append(e)
ld=json.dumps({"@context":"https://schema.org","@graph":_g},ensure_ascii=False)
MAPSVG='<svg class="mpv" viewBox="0 0 400 300" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><use href="#mapbg"/><g transform="translate(200 150)"><path d="M0 0C-24-24-32-38-32-52a32 32 0 0 1 64 0c0 14-8 28-32 52z" fill="#FF8A2A" stroke="#111" stroke-width="3"/><circle cy="-52" r="11" fill="#111"/></g></svg>'
def mpa(p,cls='mp',hid=''):
    return f'<a class="{cls}" href="{p["view"]}" target="_blank" rel="noopener" aria-label="Open {p["name"]} location in Google Maps"{hid}>{p.get('svg',MAPSVG)}<span class="mpl"><span>{p["addrLabel"]}</span><b>Open &#8250;</b></span></a>'
_pts=[p for p in PROPS if p['lat']]
_l0=sum(p['lat'] for p in _pts)/len(_pts);_g0=sum(p['lng'] for p in _pts)/len(_pts)
_xy=lambda p:((p['lng']-_g0)*97.7,(_l0-p['lat'])*111.2)
_X=[_xy(p)[0] for p in _pts];_Y=[_xy(p)[1] for p in _pts]
_s=min(250/(max(_X)-min(_X)+.5),170/(max(_Y)-min(_Y)+.5));_cx=(max(_X)+min(_X))/2;_cy=(max(_Y)+min(_Y))/2
def _pos(p):
    x,y=_xy(p);return 200+(x-_cx)*_s,138+(y-_cy)*_s
def mapsvg(me):
    o='<svg class="mpv" viewBox="0 0 400 300" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><rect width="400" height="300" fill="#ECE8DE"/><path d="'+''.join(f'M{i} 0V300M0 {i}H400' for i in range(0,401,50))+'" stroke="#E2DDD0" stroke-width="1" fill="none"/>'
    seen=set()
    for p in _pts:
        x,y=_pos(p);k=(round(x),round(y))
        if p is me or k in seen:continue
        seen.add(k);o+=f'<circle cx="{x:.0f}" cy="{y:.0f}" r="7" fill="#B9B3A6"/><circle cx="{x:.0f}" cy="{y:.0f}" r="2.5" fill="#fff"/>'
    x,y=_pos(me)
    o+=f'<g transform="translate({x:.0f} {y:.0f}) scale(.72)"><path d="M0 0C-24-24-32-38-32-52a32 32 0 0 1 64 0c0 14-8 28-32 52z" fill="#FF8A2A" stroke="#111" stroke-width="3"/><circle cy="-52" r="11" fill="#111"/></g></svg>'
    return o
for p in PROPS:
    if p['lat']:p['svg']=mapsvg(p)
for p in PROPS:p['mapHtml']=mpa(p,'mp')
def card(i,p):
    soon=p['status']=='soon'
    bdc='g' if p['type']=='Girls only' else ('s' if soon else '')
    bd=f'<span class="bd {bdc}">{p["type"]}</span>'
    ttl=f'<h3>{p["base"]}'+(f'<small>{p["label"]}</small>' if p['label'] else '')+'</h3>'
    m=f'<div class="pm"><a class="btn sm" href="{p["dir"]}" target="_blank" rel="noopener"><svg class="ic" viewBox="0 0 24 24"><use href="#i-nav"/></svg>Get directions</a><a class="tl2" href="{p["view"]}" target="_blank" rel="noopener">View on map</a></div>'
    ad=f'<p class="ad">{p["address"]}</p>'
    if soon:
        pi=f'<div class="pi">{mpa(p,"mp")}{bd}</div>';kf=(f'<p class="hl op">Opening: {p["opening"]}</p>' if p['opening'] else '<p class="hl op">Opening soon. Enquire to get updates.</p>');btn='Enquire about opening'
    else:
        pi=f'<div class="pi"><img loading="lazy" width="600" height="450" src="{p['cover']}" alt="{p['name']}, Noida">{mpa(p,"mp"," hidden")}{bd}<div class="vt" role="group" aria-label="Photo or map"><button type="button" data-v="p" aria-pressed="true">Photos</button><button type="button" data-v="m" aria-pressed="false">Map</button></div></div>'
        prc=f'<b>{p["price"]}</b> / month' if p['price'] else 'Price on enquiry'
        kf=f'<dl class="kf"><div><dt>Sharing</dt><dd>Single &middot; Double &middot; Triple</dd></div><div><dt>Starting from</dt><dd>{prc}</dd></div></dl><p class="hl">AC rooms &middot; Wi-Fi &middot; Daily meals &middot; CCTV</p>';btn='View property'
    return f'<article class="pc" data-s="{p["sector"]}">{pi}<div class="pb"><span class="pt">Sector {p["sector"]}, Noida</span>{ttl}{kf}{ad}{m}<button type="button" class="btn p" data-p="{p["id"]}">{btn}</button></div></article>'
cards=''.join(card(i,p) for i,p in enumerate(PROPS))
def _lc(s):
    L=[p for p in PROPS if p['sector']==s];nl=sum(1 for p in L if p['status']=='live');ns=len(L)-nl;ng=sum(1 for p in L if p['type']=='Girls only')
    ex=([f'{ng} girls-only'] if ng else [])+([f'{ns} coming soon'] if ns else [])
    main=[f'{nl} PG'+('s' if nl>1 else '')] if nl else []
    return ' &middot; '.join(main+ex),' · '.join(ex)
lcs=''.join(f'<button type="button" class="lc2" data-s="{s}" data-n="{_lc(s)[1]}" aria-pressed="false"><span class="ln">{s}</span><span class="lt">Sector {s}</span><span class="lcn">{_lc(s)[0]}</span></button>' for s in secs)
soonn=len(PGJ)-len(live)
cnt=f'{len(live)} PGs across {len(lsecs)} sectors'+(f', with {soonn} more opening soon.' if soonn else '.')
OFFICE={'view':'https://maps.app.goo.gl/5hyjQu5qbqz6n23t6','name':'PG WALAAH office','addrLabel':'BH 118, Sector 70, Noida'}
MINP='₹{:,}'.format(min(x['price'] for x in PGJ if x.get('price')))
h=open(P('tools','template.html'),encoding='utf-8').read()
GJ=json.load(open(P('data','gallery.json'),encoding='utf-8'))
cats=[]
for g in GJ:
    if g['category'] not in cats:cats.append(g['category'])
cslug=lambda c:re.sub(r'[^a-z]+','-',c.lower()).strip('-')
gal=''.join(f'<figure data-c="{cslug(g["category"])}"><img loading="lazy" width="560" height="700" src="images/gallery/{g["file"]}" alt="{html.escape(g["caption"])}"><figcaption>{html.escape(g["caption"])}</figcaption></figure>' for g in GJ)
chips=''.join(f'<button type="button" data-f="{cslug(c)}">{c}</button>' for c in cats)
for k,v in {'GAL':gal,'CHIPS':chips,'MINP':MINP,'CARDS':cards,'LCS':lcs,'VMAP':mpa(OFFICE,'mp'),'CNT':cnt,'NP':str(len(live)),'NT':str(len(PGJ)),'NS':str(len(lsecs)),'PJSON':json.dumps(PROPS,ensure_ascii=False),'OPTS':opts,'NAMES':names,'FLIST':flist,'LD':ld}.items():h=h.replace('{{'+k+'}}',v)
open(P('index.html'),'w',encoding='utf-8').write(h)
print('index.html ban gayi:',len(h)//1024,'KB |',len(PROPS),'PGs')
for w in WARN:print('WARNING:',w)
