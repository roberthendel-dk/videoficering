"""Test af Video-værksted. Kræver playwright, Pillow, numpy, ffmpeg og Chrome.
Kør: python3 tests/test.py [mappe til filer]"""
import json,os,re,subprocess,sys,tempfile,time,zipfile
from pathlib import Path
import numpy as np
from PIL import Image,ImageDraw
from playwright.sync_api import sync_playwright
ROD=Path(__file__).resolve().parent.parent;UD=Path(sys.argv[1] if len(sys.argv)>1 else tempfile.mkdtemp());UD.mkdir(exist_ok=True,parents=True)
CHROME=os.environ.get('CHROME','/usr/bin/google-chrome');fejl=[];antal=0
def ok(navn,x,info=''):
    global antal;antal+=1
    if not x:fejl.append(navn)
    print(('ok    ' if x else 'FEJL  ')+navn,info,flush=True)
def ff(*a):subprocess.run(['ffmpeg','-v','error','-y',*map(str,a)],check=True)
def probe(f):return json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-show_format','-of','json',str(f)]))
def billede(f,n):
    ff('-i',f,'-vf',f"select=eq(n\\,{n})",'-frames:v',1,UD/'b.png');return np.asarray(Image.open(UD/'b.png').convert('RGB')).astype(int)
def lyd(f):return np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',str(f),'-ac','1','-ar','48000','-f','f32le','-']),dtype=np.float32)
# ---- Testfiler. Øverste halvdel rød, nederste blå, så drejning kan ses
def rb(w,h):
    i=Image.new('RGB',(w,h),(200,40,40));ImageDraw.Draw(i).rectangle([0,h//2,w,h],fill=(30,60,200));return i
def filer():
    rb(1600,1000).save(UD/'liggende.jpg',quality=92)
    e=Image.Exif();e[0x0112]=6;e[0x010e]='HEMMELIGTEKST';e.get_ifd(0x8825).update({1:'N',2:(55.0,13.0,45.0),3:'E',4:(11.0,45.0,33.0)})
    rb(1000,1600).rotate(90,expand=True).save(UD/'drejet.jpg',exif=e,quality=92) # gemt liggende, skal vises stående
    rb(4800,3200).save(UD/'stort.jpg',quality=90)
    ff('-f','lavfi','-i','color=0xc82828:s=640x360:r=30:d=4','-f','lavfi','-i','color=0x1e3cc8:s=640x360:r=30:d=4','-f','lavfi','-i','sine=880:d=4','-filter_complex','[0][1]vstack','-c:v','libx264','-pix_fmt','yuv420p','-c:a','aac',UD/'klip.mp4')
    ff('-i',UD/'klip.mp4','-vf','transpose=1','-c:v','libx264','-pix_fmt','yuv420p','-an',UD/'t.mp4')
    ff('-display_rotation','90','-i',UD/'t.mp4','-c','copy',UD/'telefon.mov')
    ff('-f','lavfi','-i','testsrc2=s=640x360:r=25:d=5','-f','lavfi','-i','sine=440:d=5','-c:v','libvpx-vp9','-b:v','1M','-c:a','libopus',UD/'klip.webm')
    for i,h in enumerate([500,700,900,1100]):ff('-f','lavfi','-i',f'sine={h}:d=2',UD/f'tone{i}.wav')
    ff('-f','lavfi','-i','sine=200:d=3','-q:a',4,UD/'musik.mp3');ff('-f','lavfi','-i','anullsrc=r=48000:cl=mono','-t',2,UD/'tavs.wav')
    (UD/'logo.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 60"><rect width="200" height="60" fill="#00aa44"/></svg>');(UD/'ikke.jpg').write_text('ikke et billede')
filer()
KLIK=lambda g,a:g.click(f'#spoerg footer button:nth-child({a})')
def saet(g,js):g.evaluate('()=>{'+js+';aendret()}')
def ny(b,**k):
    c=b.new_context(viewport={'width':1280,'height':900},accept_downloads=True,locale=k.pop('locale','da-DK'),**k);g=c.new_page();g.set_default_timeout(120000);g.fejl=[];g.net=[]
    g.on('pageerror',lambda e:g.fejl.append(str(e)));g.on('console',lambda m:g.fejl.append(m.text) if m.type=='error' else None);g.on('request',lambda r:g.net.append(r.url));aabn(g);return g
def aabn(g):g.goto((ROD/'index.html').as_uri());g.evaluate('klar')
def lav(g,navn):
    g.click('#lav');g.wait_for_timeout(300)
    with g.expect_download(timeout=280000) as d:
        if g.evaluate("$('spoerg').open"):KLIK(g,2)
    f=UD/navn;d.value.save_as(f);g.wait_for_function('!laver');return f,d.value.suggested_filename
def ind(g,*n):g.evaluate('()=>{}');g.set_input_files('#fmedie',[str(UD/x) for x in n])
def vent(g,js):g.wait_for_function(js)
VENTETID=lambda g:g.wait_for_timeout(700)

with sync_playwright() as P:
    b=P.chromium.launch(executable_path=CHROME,args=['--use-fake-device-for-media-stream','--use-fake-ui-for-media-stream','--autoplay-policy=no-user-gesture-required']);print('Chrome',b.version)
    # ---- Sprog
    g=ny(b);r=g.evaluate('''()=>{let a=Object.keys(U.da),e=Object.keys(U.en),h=document.documentElement.outerHTML,b=[...document.querySelectorAll('[data-t],[data-p],[data-a]')].flatMap(x=>[x.dataset.t,x.dataset.p,x.dataset.a]).filter(Boolean);
      return{ens:a.join()==e.join(),mangler:b.filter(k=>!U.da[k]),tomme:a.filter(k=>!U.da[k]||!U.en[k]),pladser:a.filter(k=>(U.da[k].match(/\\{\\d/g)||[]).sort().join()!=(U.en[k].match(/\\{\\d/g)||[]).sort().join()),ubrugt:a.filter(k=>h.split(new RegExp("['\\"]"+k+"['\\"]")).length<2&&!/^m[a-z]+|^b\\d/.test(k))}}''')
    ok('sprog: samme nøgler, ingen tomme eller manglende',r['ens'] and not r['mangler'] and not r['tomme'] and not r['pladser'],r)
    ok('dansk browser giver dansk',g.evaluate("document.documentElement.lang")=='da');e=ny(b,locale='en-GB');ok('engelsk browser giver engelsk',e.inner_text('#lav')=='Make video')
    for u in('da','en'):
        g.click(f'[data-ui={u}]');g.evaluate("document.querySelectorAll('details').forEach(d=>d.open=true)")
        o=g.evaluate("[...document.querySelectorAll('button')].filter(b=>b.offsetParent&&b.scrollWidth>b.clientWidth+1).map(b=>b.textContent)");ok(f'knapper kan rumme teksten ({u})',not o,o)
    g.click('[data-ui=da]')
    # ---- Manuskript
    ok('rens: numre, streger og citationstegn',g.evaluate(r'''rens('1. Første linje\n2. "Anden linje"\n3. **Tredje**')''')==['Første linje','Anden linje','Tredje'])
    ok('rens: datoer bliver stående',g.evaluate(r"rens('2. maj åbner havnen\n- Den var lukket i 2 år')")==['2. maj åbner havnen','Den var lukket i 2 år'])
    g.fill('[data-s=artikel]','Havnen fik 1.200 besøgende på to dage. Den koster 3,5 mio. kr. og åbner klokken 10.');g.fill('[data-s=manus]','1200 kom på 2 dage\nDen koster 3,5 mio.\nDer kom 85 både\nHavnen åbner klokken 10.00')
    ok('tal, der ikke er i artiklen, bliver fundet',g.evaluate('ukendteTal(p)')==['85'],g.evaluate('ukendteTal(p)'))
    g.click('#delop');ok('fire linjer giver fire scener',g.evaluate('p.scener.length')==4)
    ind(g,'liggende.jpg');vent(g,'p.scener[0].medie');ids=g.evaluate('p.scener.map(s=>s.id)')
    g.fill('[data-s=manus]','Ny første linje\n1200 kom på 2 dage\nDen koster 3,6 mio.\nDer kom 85 både\nHavnen åbner klokken 10.00');g.click('#delop')
    ok('indsat og rettet linje flytter ikke billeder',g.evaluate('p.scener.map(s=>s.id)').__getitem__(slice(1,5))==ids and g.evaluate('!!p.scener[1].medie&&!p.scener[0].medie'))
    g.fill('[data-s=manus]','Ny første linje');g.click('#delop');ok('fjernede scener bliver vist først',g.evaluate("$('spoerg').open") and g.locator('#liste li').count()==4);KLIK(g,1);ok('Annullér ændrer intet',g.evaluate('p.scener.length')==5)
    g.context.grant_permissions(['clipboard-read','clipboard-write']);g.click('#prompt');VENTETID(g);x=g.evaluate('navigator.clipboard.readText()');ok('prompten indeholder artiklen og følger videoens sprog','1.200 besøgende' in x and x.startswith('Skriv'))
    ok('ingen fejl i konsollen, del 1',not g.fejl,g.fejl)
    # ---- Eksempel i tre formater, billede og lyd
    g=ny(b);g.click('#eks');vent(g,'p.scener.length==5')
    ok('eksemplet har ingen mangler',g.evaluate('mangler()')==[],g.evaluate('mangler()'))
    for i in range(4):
        g.evaluate(f'vaelgScene({i})');g.click('#lydfil');g.set_input_files('#flyd',str(UD/f'tone{i}.wav'));vent(g,f'p.scener[{i}].speak')
    for f,w,h in(('9:16',1080,1920),('1:1',1080,1080),('16:9',1920,1080)):
        g.click(f'[data-f="{f}"]');v,n=lav(g,'eksempel-'+f.replace(':','x')+'.mp4');q=probe(v);vs=[s for s in q['streams'] if s['codec_type']=='video'][0];au=[s for s in q['streams'] if s['codec_type']=='audio'][0];ial=g.evaluate('plan(p).ialt')
        ok(f'{f}: størrelse, codec, varighed',(vs['width'],vs['height'],vs['codec_name'],au['codec_name'])==(w,h,'h264','aac') and abs(float(vs['duration'])-ial)<.05 and abs(float(vs['duration'])-float(au['duration']))<.1 and int(vs['nb_frames'])==round(ial*25),(n,vs['duration'],au['duration']))
        ok(f'{f}: afkodes uden fejl',subprocess.run(['ffmpeg','-v','error','-i',str(v),'-f','null','-'],capture_output=True).stderr==b'')
        for T in(1.2,round(g.evaluate('plan(p).dele[1].fra'),2)+.16,round(g.evaluate('plan(p).dele[2].fra')+.8,2)):
            fr=round(T*25);a=billede(v,fr);px=np.array(g.evaluate(f'''()=>{{let c=new OffscreenCanvas({w},{h}),x=c.getContext('2d');tegn(x,p,{fr}/25,medier);let d=x.getImageData(0,0,{w},{h}).data,u=[];for(let i=0;i<d.length;i+=4*997)u.push(d[i],d[i+1],d[i+2]);return u}}''')).reshape(-1,3);c=a.reshape(-1,3)[::997];d=np.abs(c-px).mean();ok(f'{f}: billedet ligner visningen ved {fr/25:.2f} s',d<4,round(float(d),2))
    s=lyd(v);D=g.evaluate('plan(p).dele.map(d=>d.fra)')
    for i,hz in enumerate([500,700,900,1100]):
        t0=D[i]+.2;a=s[int((t0+.3)*48000):int((t0+1.3)*48000)];top=np.argmax(np.abs(np.fft.rfft(a)))*48000/len(a);st=s[int((t0-.15)*48000):int((t0+.3)*48000)];start=np.argmax(np.abs(st)>.02)/48000-.15
        ok(f'speak {i+1} ligger rigtigt',abs(top-hz)<8 and abs(start)<.05,(round(float(top)),round(float(start),3)))
    ok('lyden overstyrer ikke',np.abs(s).max()<.99,round(float(np.abs(s).max()),2))
    # ---- Klip, drejning, GPS, logo, musik
    g=ny(b);ind(g,'liggende.jpg','drejet.jpg','stort.jpg','klip.mp4','telefon.mov','klip.webm');vent(g,'p.scener.length==6');VENTETID(g)
    ok('store fotos bliver skaleret',g.evaluate('Math.max(medier[p.scener[2].medie].w,medier[p.scener[2].medie].h)')==3000)
    m=g.evaluate('p.scener.map(s=>[p.filer[s.medie].w,p.filer[s.medie].h])');ok('EXIF- og videodrejning bliver fulgt',m[1]==[1000,1600] and m[4][0]==640 and m[4][1]==720,m)
    farver=g.evaluate('''()=>p.scener.slice(0,5).map(s=>{let m=medier[s.medie],c=new OffscreenCanvas(10,10),x=c.getContext('2d');x.drawImage(m.kilde,0,0,10,10);let a=x.getImageData(5,1,1,1).data,b=x.getImageData(5,8,1,1).data;return a[0]>a[2]&&b[2]>b[0]})''');ok('rød øverst og blå nederst i alle filer',all(farver),farver)
    ok('manglende kredit bliver meldt',sum('kredit' in x for x in g.evaluate('mangler()'))==6)
    ind_=str(UD/'ikke.jpg');g.set_input_files('#fmedie',ind_);g.wait_for_selector('#msg:not([hidden])');ok('ulæselig fil forklares','ikke.jpg' in g.inner_text('#msg'));g.click('#msg button')
    g.evaluate('vaelgScene(0)');g.set_input_files('#flogo',str(UD/'logo.svg'));vent(g,'p.stil.logo')
    g.evaluate("lydtil='speak'");g.set_input_files('#flyd',str(UD/'tavs.wav'));g.wait_for_selector('#msg:not([hidden])');ok('tavs optagelse bliver afvist','ingen lyd' in g.inner_text('#msg'));g.click('#msg button')
    g.evaluate("lydtil='musik'");g.set_input_files('#flyd',str(UD/'musik.mp3'));g.wait_for_selector('#spoerg[open]');KLIK(g,2);vent(g,'p.musik.medie')
    saet(g,"p.scener.forEach((s,i)=>{s.tekst='Scene '+(i+1)+' på Mågeø';p.filer[s.medie].kredit='Prøve Prøvesen'});p.scener[3].varighed=6;p.scener[1].hele=true;p.stil.maerke;p.titel='Æblegrød på øen'")
    v,n=lav(g,'klip.mp4.mp4');ok('filnavn uden særtegn',n=='aeblegroed-paa-oeen-9x16-da.mp4',n)
    D=g.evaluate('plan(p).dele.map(d=>[d.fra,d.til])');a=billede(v,round((D[3][0]+5.5)*25));ok('klip kortere end scenen fryser sidste billede',a[300,540,0]>150 and a[1800,540,2]>150,(a[300,540].tolist(),a[1800,540].tolist()))
    a=billede(v,round((D[4][0]+1.5)*25));ok('telefonklip vender rigtigt i videoen',a[300,540,0]>150 and a[1800,540,2]>150)
    a=billede(v,40);ok('logoet er med i sin egen farve',np.abs(a[int(1920*.14)+20,1080-65-30]-[0,170,68]).max()<25,a[int(1920*.14)+20,1080-65-30].tolist())
    s=lyd(v);i=int((D[3][0]+1)*48000);S=np.abs(np.fft.rfft(s[i:i+48000]));ok('klippets lyd er med, og musikken er dæmpet',S[880]>S[200]*2,(round(float(S[880])),round(float(S[200]))));i=int(1*48000);S0=np.abs(np.fft.rfft(s[i:i+48000]));ok('musikken er højere uden anden lyd',S0[200]>S[200]*2,(round(float(S0[200])),round(float(S[200]))))
    raa=v.read_bytes();ok('ingen GPS eller fotodata i MP4',b'HEMMELIG' not in raa and b'Exif' not in raa)
    g.evaluate('vaelgScene(1)')
    with g.expect_download() as d:g.click('#still')
    d.value.save_as(UD/'still.png');raa=(UD/'still.png').read_bytes();ok('stillbillede i fuld størrelse uden metadata',Image.open(UD/'still.png').size==(1080,1920) and b'HEMMELIG' not in raa and b'eXIf' not in raa)
    # ---- Projektfil, genindlæsning, fortryd
    NU='JSON.stringify(p,(k,v)=>v&&typeof v=="object"&&!Array.isArray(v)?Object.fromEntries(Object.entries(v).sort()):v)';j=g.evaluate(NU)
    with g.expect_download() as d:g.click('#gem')
    d.value.save_as(UD/'p.videoprojekt');z=zipfile.ZipFile(UD/'p.videoprojekt');ok('projektfilen er gyldig ZIP med originalerne',z.testzip() is None and any(z.read(k)==(UD/'drejet.jpg').read_bytes() for k in z.namelist()),len(z.namelist()))
    VENTETID(g);aabn(g);ok('genindlæsning bevarer alt',g.evaluate(NU)==j and g.evaluate('p.scener.every(s=>medier[s.medie])'))
    q=ny(b);q.set_input_files('#fproj',str(UD/'p.videoprojekt'));vent(q,'p.scener.length==6');ok('projektfil giver samme projekt på en anden computer',q.evaluate(NU)==j)
    d=bytearray((UD/'p.videoprojekt').read_bytes());d[len(d)//2]^=255;(UD/'fejl.videoprojekt').write_bytes(d);q.set_input_files('#fproj',str(UD/'fejl.videoprojekt'));q.wait_for_selector('#msg:not([hidden])');ok('beskadiget projekt bliver afvist, og arbejdet bliver stående','beskadiget' in q.inner_text('#msg') and q.evaluate('p.scener.length')==6)
    g.evaluate('vaelgScene(2)');g.click('#slet');ok('slet',g.evaluate('p.scener.length')==5);g.click('#undo');ok('Fortryd bevarer alt',g.evaluate(NU)==j);g.click('[data-ui=en]');ok('skift af appens sprog ændrer ikke projektet',g.evaluate(NU)==j);g.click('[data-ui=da]')
    # ---- To faner
    g.wait_for_timeout(900);h=g.context.new_page();aabn(h);h.fill('[data-s=titel]','Nyere');VENTETID(h);h.wait_for_timeout(300);g.fill('[data-s=titel]','Gammel fane');VENTETID(g);g.wait_for_timeout(300);h.reload();h.evaluate('klar');ok('gammel fane overskriver ikke nyere arbejde',h.evaluate('p.titel')=='Nyere' and g.is_visible('#msg'));h.close()
    # ---- Engelsk udgave
    q.click('#msg button');fk=q.evaluate('p.scener.map(s=>s.medie)');q.click('#oversaet');KLIK(q,2);vent(q,"p.sprog=='en'");ok('engelsk udgave beholder billeder og viser den gamle tekst',q.evaluate('p.scener.map(s=>s.medie)')==fk and 'Mågeø' in q.inner_text('#org'));ok('uoversatte scener bliver meldt',sum('oversat' in x for x in q.evaluate('mangler()'))==6)
    q.fill('[data-s=manus]','\n'.join(f'Scene {i} in English' for i in range(1,7)));q.click('#delop');ok('oversatte linjer følger billederne',q.evaluate('p.scener.map(s=>s.medie)')==fk and q.evaluate("p.scener.every(s=>/English/.test(s.tekst))"))
    # ---- Genbrug af fotos
    f=ny(b);f.click('#eks');vent(f,'p.scener.length==5');f.evaluate("vaelgScene(1)");f.fill('#zoom','2');k=f.evaluate('p.scener[0].medie');f.click(f'[data-g={k}]')
    ok('foto kan bruges i flere scener',f.evaluate('p.scener[1].medie')==k and f.evaluate('Object.keys(p.scener[1].zoom).length')==0);f.fill('#zoom','2.5');ok('hver scene har sin egen beskæring',f.evaluate("p.scener[0].zoom['9:16']===undefined&&p.scener[1].zoom['9:16']==2.5"))
    f.click('#samme');ok('ny scene med samme billede',f.evaluate("p.scener.length==6&&valgt==2&&p.scener[2].medie==p.scener[1].medie&&p.scener[2].zoom['9:16']==2.5&&p.scener[2].tekst==''&&p.scener[2].id!=p.scener[1].id"));f.fill('[data-c=tekst]','Samme foto igen');ok('manuskriptet følger med','Samme foto igen' in f.input_value('[data-s=manus]').split(chr(10))[2])
    f.evaluate('vaelgScene(0)');f.click('#fjernm');ok('fjernes fotoet ét sted, bliver det i de andre',f.evaluate('p.scener[1].medie')==k and f.evaluate('mangler()')==['Scene 1 mangler et billede'],f.evaluate('mangler()'))
    with f.expect_download() as d:f.click('#gem')
    d.value.save_as(UD/'g.videoprojekt');z=zipfile.ZipFile(UD/'g.videoprojekt');ok('et genbrugt foto ligger kun én gang i projektfilen',len(z.namelist())==len(set(z.namelist()))==1+f.evaluate('iBrug(p).size'))
    f.click('[data-g]:nth-child(1)');f.screenshot(path=UD/'genbrug.png');ind(f,'klip.mp4');vent(f,"p.filer[p.scener[0].medie].slags=='klip'");k=f.evaluate('p.scener[0].medie');f.evaluate('vaelgScene(1)');f.click(f'[data-g={k}]');v,_=lav(f,'genbrug.mp4');n=round((f.evaluate('plan(p).dele[1].fra')+.16)*25);x=billede(v,n);ok('samme klip i to scener efter hinanden',x[300,540,0]>150 and x[1800,540,2]>150);ok('ingen fejl i konsollen, genbrug',not f.fejl,f.fejl)
    # ---- Klip over flere scener. Testklippet har en tone, der stiger jævnt, og et hvidt felt, der flytter sig
    ff('-f','lavfi','-i',"color=black:s=640x360:r=25:d=10,drawbox=x=0:y=0:w=10:h=10:color=black,geq=lum='if(lt(X,64*T),235,16)':cb=128:cr=128",'-f','lavfi','-i','aevalsrc=0.3*sin(2*PI*(300*t+50*t*t)):s=48000:d=10','-c:v','libx264','-pix_fmt','yuv420p','-c:a','pcm_s16le',UD/'rampe.mov')
    f=ny(b);f.click('[data-f="16:9"]');ind(f,'rampe.mov');vent(f,'p.scener.length==1');ok('klip uden tekst giver scenen klippets længde',f.evaluate('p.scener[0].varighed')==10);f.click('#samme');ok('scenen bliver delt, og klippet fortsætter',f.evaluate('plan(p).dele.slice(0,2).map(d=>[d.kf,d.til-d.fra,d.fort])')==[[0,5,False],[5,5,True]],f.evaluate('plan(p).dele'))
    f.fill('[data-c=varighed]','2');f.click('#samme');ok('kæde på tre scener',f.evaluate('plan(p).dele[2].kf')==7);saet(f,"p.scener.forEach((s,i)=>{s.vis=false;s.tekst='x'});p.scener[2].varighed=3");v,_=lav(f,'rampe.mp4')
    def hvid(n):x=billede(v,n)[540,:,0];return (x>128).sum()/1920*10
    hop=[round(float(hvid(n)-n/25),2) for n in(50,124,126,130,174,176,240)];ok('billedet fortsætter uden hop eller overgang',max(map(abs,hop))<.12,hop)
    s=lyd(v);w=[]
    for T in(2,4.9,5.05,6.9,7.05,9):
        x=s[int((T-.05)*48000):int((T+.05)*48000)];X=np.abs(np.fft.rfft(x*np.hanning(len(x)),48000));w.append(round(float(np.argmax(X)-(300+100*T)),1))
    e=np.array([np.sqrt((s[i:i+480]**2).mean()) for i in range(48000,48000*9,480)]);ok('lyden fortsætter uden hul eller hop',max(map(abs,w))<12 and e.min()>.8*e.max(),(w,round(float(e.min()/e.max()),2)))
    saet(f,'p.scener.splice(1,0,nyScene())');ok('indsættes en scene imellem, begynder klippet forfra i stedet for at gå i stykker',f.evaluate('plan(p).dele[2].fort')==False)
    # ---- Videotyper og SVG
    f=ny(b);f.fill('[data-s=artikel]','Artikel');n=[]
    for y in('nyhed','forklaret','dybde'):f.click(f'[data-y={y}]');n.append(f.evaluate('promptTekst(p)'))
    ok('videotyperne giver hver sin prompt','15-30 sekunder' in n[0] and '45-90 sekunder' in n[1] and '2-4 minutter' in n[2] and 'undefined' not in ''.join(n));ok('videotypen bliver gemt',f.evaluate('tjek(JSON.parse(JSON.stringify(p))).type')=='dybde' and f.evaluate("tjek({scener:[]}).type")=='nyhed')
    f.set_input_files('#fmedie',str(UD/'logo.svg'));vent(f,'p.scener.length==1');ok('SVG-grafik vises hel med typen Grafik',f.evaluate("p.scener[0].hele&&p.filer[p.scener[0].medie].art=='grafik'&&medier[p.scener[0].medie].w==2400"));ok('ingen fejl i konsollen, klip og typer',not f.fejl,f.fejl)
    r=f.evaluate("[.7,1,1.4].map(z=>{let q=tjek({scener:[{tekst:'x'},{tekst:'Molen er blevet 40 meter længere'}],stil:{skala:z}});return felt(maaler,q,1).g})");ok('tekststørrelsen kan ændres',r==[52,74,104],r)
    r=f.evaluate("['kasse','linjer','ren','farve','andet'].map(k=>{let q=tjek({scener:[{tekst:'Æblerne er høstet'}],stil:{tekststil:k}}),c=new OffscreenCanvas(270,480),x=c.getContext('2d',{willReadFrequently:true});tegn(x,q,2,{});return[q.stil.tekststil,x.getImageData(0,0,270,480).data.reduce((a,v,i)=>(a*31+v*(i%97+1))%1e9,7)]})");ok('fire tekststile, ukendt stil bliver til standard',len({x[1] for x in r})==4 and r[4]==r[0],r)
    # ---- Særlige scener og navneskilte
    f=ny(b);M='Havnen åbner igen\nTAL: 120 | Der er plads til 120 både\nCITAT: "Vi har glædet os, og det er flot" | Mette Måge, havnefoged, Mågeby\nKAPITEL: Del 1 | Baggrunden\nTAL: Den kostede 3,5 mio. kr. i alt\nchapter: What now'
    f.fill('[data-s=manus]',M);f.click('#delop');r=f.evaluate("p.scener.map(s=>[s.slags,s.ekstra,s.tekst,s.navn,s.rolle])")
    ok('særlige scener bliver læst fra manuskriptet',r==[['normal','','Havnen åbner igen','',''],['tal','120','Der er plads til 120 både','',''],['citat','','Vi har glædet os, og det er flot','Mette Måge','havnefoged, Mågeby'],['kapitel','Del 1','Baggrunden','',''],['tal','3,5 mio. kr.','Den kostede 3,5 mio. kr. i alt','',''],['kapitel','','What now','','']],r)
    j=f.evaluate(NU);f.click('#delop');ok('manuskript og scener passer sammen begge veje',f.evaluate(NU)==j);ok('særlige scener må være uden billede',f.evaluate('mangler()')==['Scene 1 mangler et billede'],f.evaluate('mangler()'));ok('særlige scener bliver gemt',f.evaluate("JSON.stringify(tjek(JSON.parse(JSON.stringify(p))).scener.map(s=>[s.slags,s.ekstra,s.navn]))==JSON.stringify(p.scener.map(s=>[s.slags,s.ekstra,s.navn]))"))
    f.evaluate('vaelgScene(0)');f.fill('[data-c=navn]','Anna And');f.fill('[data-c=rolle]','borger');f.click('[data-v=en]');ok('ordene i manuskriptet følger videoens sprog','NUMBER: 120 |' in f.input_value('[data-s=manus]') and 'QUOTE:' in f.input_value('[data-s=manus]'));f.click('[data-v=da]')
    r=f.evaluate('''()=>{let ud=[],q=structuredClone(p),LT='En meget lang linje, som fylder mere end de fleste andre linjer i et manuskript, fordi den bliver ved og ved uden at stoppe, og som derfor skal gøres mindre for at kunne være på skærmen i alle formater';
      for(let f in FORMAT)for(let m of['','Mærkat'])for(let z of[.7,1,1.4])for(let k of['tal','citat','kapitel'])for(let x of['Kort',LT,'Speciallægepraksisplanlægningsstabiliseringsperiode'])for(let e of['120','1.234.567.890 kroner']){q.format=f;q.maerke=m;q.stil.skala=z;Object.assign(q.scener[1],{slags:k,tekst:x,ekstra:e,navn:'Christian Frederik von Langenavn-Hansen',rolle:'vicekontorchef i Kommunernes Fællesindkøbsforening'});let a=saerscene(maaler,q,1),F=FORMAT[f],[ft,fs,fb]=F.fri;if(a.L+a.b>F.w*(1-fs)+1||a.y<F.h*ft-1||a.y+a.h>F.h*(1-fb)+1)ud.push([f,z,k,x.slice(0,9),e,Math.round(a.b),Math.round(a.y),Math.round(a.h)])}return ud}''');ok('særlige scener holder sig inden for rammen i 324 kombinationer',not r,r[:4])
    ok('prompten nævner kun særlige scener i de lange typer',f.evaluate("['nyhed','forklaret','dybde'].map(y=>promptTekst({...p,type:y,artikel:'x'}).includes('CITAT:'))")==[False,True,True])
    f.click('#oversaet');KLIK(f,2);vent(f,"p.sprog=='en'");f.fill('[data-s=manus]','The harbour reopens\nRoom for 120 boats\nWe are happy\nBackground\nIt cost 3.5\nWhat now');f.click('#delop');ok('oversættelse beholder scenetype, tal og navn',f.evaluate("p.scener.map(s=>s.slags).join()")=='normal,tal,citat,kapitel,tal,kapitel' and f.evaluate('p.scener[2].navn')=='Mette Måge');ok('uoversatte titler bliver meldt',any('havnefoged' in x for x in f.evaluate('mangler()')),f.evaluate('mangler()'));ok('ingen fejl i konsollen, særlige scener',not f.fejl,f.fejl)
    # ---- Layout
    f=ny(b);f.set_viewport_size({'width':1340,'height':1500});f.click('#eks');vent(f,'p.scener.length==5');f.evaluate('vaelgScene(1)');f.fill('[data-c=navn]','Mette Måge');f.set_input_files('#flogo',str(UD/'logo.svg'));vent(f,'p.stil.logo');f.click('#layout');f.evaluate('scrollTo(0,0)');VENTETID(f)
    def flyt(el,X,Y):
        q=f.evaluate("e=>{let r=rammer.find(r=>r.el==e),c=$('skaerm').getBoundingClientRect(),F=FORMAT[p.format];return[c.left+(r.x+r.b/2)/F.w*c.width,c.top+(r.y+r.h/2)/F.h*c.height,c.left+%f*c.width,c.top+%f*c.height]}"%(X,Y),el);f.mouse.move(q[0],q[1]);f.mouse.down();f.mouse.move(q[0]+9,q[1]+9);f.mouse.move(q[2],q[3],steps=3);f.mouse.up();VENTETID(f)
    ok('alle fem elementer kan flyttes',sorted(f.evaluate('rammer.map(r=>r.el)'))==['kredit','logo','maerke','skilt','tekst'])
    M="e=>{let r=rammer.find(r=>r.el==e);return[(r.x+r.b/2)/1080,(r.y+r.h/2)/1920]}"
    for el,X,Y in(('tekst',.55,.3),('skilt',.4,.6),('kredit',.6,.72),('maerke',.5,.45),('logo',.3,.52)):
        flyt(el,X,Y);u=f.evaluate(M,el);ok('træk: '+el,abs(u[0]-X)<.03 and abs(u[1]-Y)<.03,[round(v,3) for v in u])
    a=f.evaluate("p.stil.layout['9:16'].tekst");f.evaluate('vaelgScene(4)');VENTETID(f);ok('flytningen gælder også andre scener',abs(f.evaluate("rammer.find(r=>r.el=='tekst').y")/1920-a['y'])<.002,a)
    f.evaluate('vaelgScene(1)');VENTETID(f);f.click("[data-e=logo]");f.focus('#skaerm');x=f.evaluate(M,'logo');f.keyboard.press('Shift+ArrowRight');VENTETID(f);ok('piletaster flytter',abs(f.evaluate(M,'logo')[0]-x[0]-40/1080)<.002)
    f.click('#undo');VENTETID(f);ok('Fortryd ved flytning',abs(f.evaluate(M,'logo')[0]-x[0])<.002)
    x=f.evaluate("rammer.find(r=>r.el=='tekst').x");f.click('[data-j=hoejre]');VENTETID(f);ok('skift af justering flytter ikke teksten',abs(f.evaluate("rammer.find(r=>r.el=='tekst').x")-x)<2)
    ok('1:1 er ikke ændret',f.evaluate("!p.stil.layout['1:1']"));f.click('#lkopi');ok('layout kan bruges i de andre formater',f.evaluate("JSON.stringify(p.stil.layout['16:9'])==JSON.stringify(p.stil.layout['9:16'])"));ok('kopi og original er uafhængige',f.evaluate("p.stil.layout['16:9']!==p.stil.layout['9:16']"))
    ttf=subprocess.check_output(['fc-match','-f','%{file}','DejaVu Serif:bold']).decode();f.set_input_files('#ffont',ttf);vent(f,"p.stil.font=='egen'");ok('egen skrifttype bliver brugt',f.evaluate("(()=>{saetFont(p);maaler.font='bold 80px '+FONT;let a=maaler.measureText('Mågeby').width;maaler.font='bold 80px '+FONTE.helvetica;return Math.abs(a-maaler.measureText('Mågeby').width)>10})()"))
    f.set_input_files('#ffont',str(UD/'ikke.jpg'));f.wait_for_selector('#msg:not([hidden])');ok('ugyldig skriftfil bliver afvist',f.evaluate("p.stil.font=='egen'&&Object.values(p.filer).filter(x=>x.slags=='font').length==1"));f.click('#msg button')
    j=f.evaluate('JSON.stringify(p.stil)');f.fill('#laynavn','Avisen');f.click('#gemlay');vent(f,"$('mine').value=='Avisen'");VENTETID(f)
    with f.expect_download() as d:f.click('#gem')
    d.value.save_as(UD/'lay.videoprojekt');VENTETID(f);aabn(f);ok('layout og skrifttype overlever genindlæsning',f.evaluate('JSON.stringify(p.stil)')==j and f.evaluate("[...document.fonts].length>=1&&!!medier[p.stil.fontfil]"))
    f.click('#ny');KLIK(f,2);vent(f,'!p.scener.length');ok('ny video begynder med standardlayoutet',f.evaluate("Object.keys(p.stil.layout).length")==0);f.click('#eks');vent(f,'p.scener.length==5');f.click('#layout');f.select_option('#mine','Avisen');vent(f,"p.stil.layout['9:16']");ok('gemt layout kan bruges igen med logo og skrift',f.evaluate('JSON.stringify(p.stil)')==j and f.evaluate('p.scener.length')==5)
    u=ny(b);u.set_input_files('#fproj',str(UD/'lay.videoprojekt'));vent(u,'p.scener.length==5');ok('projektfilen tager layout og skrift med til en anden computer',u.evaluate('JSON.stringify(p.stil)')==j and u.evaluate('!!medier[p.stil.fontfil]'))
    f.evaluate('vaelgScene(0)');VENTETID(f);f.evaluate("p.scener.forEach(s=>s.navn='')");v,_=lav(f,'layout.mp4');px=np.array(f.evaluate("()=>{let c=new OffscreenCanvas(1080,1920),x=c.getContext('2d');tegn(x,p,40/25,medier);let d=x.getImageData(0,0,1080,1920).data,u=[];for(let i=0;i<d.length;i+=4*997)u.push(d[i],d[i+1],d[i+2]);return u}")).reshape(-1,3);ok('videoen følger layoutet, uden hjælpestreger',np.abs(billede(v,40).reshape(-1,3)[::997]-px).mean()<4)
    f.click('#sletlay');KLIK(f,2);vent(f,"!layouts.length");ok('layout kan slettes',True)
    r=f.evaluate('''()=>{let ud=[],q=structuredClone(p),T=['Kort','En meget lang linje, som fylder mere end de fleste andre linjer i et manuskript, fordi den bliver ved og ved uden at stoppe, og som derfor skal gøres mindre'];q.scener[1].navn='Christian Frederik von Langenavn-Hansen';q.scener[1].rolle='vicekontorchef i Kommunernes Fællesindkøbsforening';q.scener[1].slags='normal';
      for(let f in FORMAT)for(let x of[0,.5,1])for(let y of[0,.5,1])for(let ah of['v','m','h'])for(let av of['t','b'])for(let tx of T){q.format=f;q.scener[1].tekst=tx;let e={x,y,ah,av};q.stil.layout={[f]:{tekst:e,skilt:e,kredit:e,maerke:e,logo:e}};let F=FORMAT[f],c=new OffscreenCanvas(F.w/20,F.h/20),R=[];tegn(c.getContext('2d'),q,plan(q).dele[1].fra+2,medier,{},R);for(let r of R)if(r.x<-1||r.y<-1||r.x+r.b>F.w+1||r.y+r.h>F.h+1)ud.push([f,x,y,ah,av,r])}return ud}''');ok('intet kan flyttes ud af billedet i 324 kombinationer',not r,r[:2]);ok('ødelagte layoutdata bliver sorteret fra',f.evaluate("JSON.stringify(tjek({scener:[],stil:{layout:{'9:16':{tekst:{x:'a',y:1},logo:{x:9,y:-4,ah:'q',av:'b'}},x:{}},rund:999}}).stil.layout)")=='{"9:16":{"logo":{"x":1,"y":0,"ah":"v","av":"b"}}}');ok('ingen fejl i konsollen, layout',not f.fejl,f.fejl)
    # ---- Slutbillede
    f=ny(b);f.set_viewport_size({'width':1340,'height':1500});f.click('#eks');vent(f,'p.scener.length==5');f.set_input_files('#flogo',str(UD/'logo.svg'));vent(f,'p.stil.logo');f.click('[data-k=slut]');VENTETID(f)
    ok('slutbilledet har sit eget panel',f.is_visible('#slutp') and not f.is_visible('#scene'));f.fill('[data-s=slutlinje]','eksempel.dk');f.fill('#slutsek','4');f.press('#slutsek','Tab');ok('varighed på slutbilledet',abs(f.evaluate('(d=>d.til-d.fra)(plan(p).dele.at(-1))')-4)<.01)
    f.click('#layout');f.evaluate('scrollTo(0,0)');VENTETID(f);ok('fire elementer på slutbilledet',sorted(f.evaluate('rammer.map(r=>r.el)'))==['skredit','slinje','slogo','stekst'],f.evaluate('rammer.map(r=>r.el)'))
    for el,X,Y in(('stekst',.5,.3),('slinje',.5,.6),('skredit',.45,.75),('slogo',.5,.5)):flyt(el,X,Y);u=f.evaluate(M,el);ok('træk på slutbilledet: '+el,abs(u[0]-X)<.03 and abs(u[1]-Y)<.03,[round(v,3) for v in u])
    ok('scenernes layout er uændret',f.evaluate("ELEMENTER.slice(0,5).every(e=>!p.stil.layout['9:16'][e])"));n=[]
    for k in('felt','tekst','accent','egen','billede'):f.select_option('[data-s="stil.slutbg"]',k);n.append(f.evaluate("(()=>{let c=new OffscreenCanvas(108,192),x=c.getContext('2d');tegn(x,p,plan(p).dele.at(-1).fra+2,medier);let m=slutfoto(p,medier),q=slutfarver(p,m);return[[...x.getImageData(4,4,1,1).data].join(),q.bg?kontrast(q.bg,q.fg):21]})()"))
    ok('fem baggrunde med læselig tekst',len({x[0] for x in n})==5 and all(x[1]>=4.5 for x in n),n)
    f.set_input_files('#fslut',str(UD/'liggende.jpg'));vent(f,'p.slutmedie');j=f.evaluate(NU);VENTETID(f);aabn(f);ok('slutbilledet overlever genindlæsning',f.evaluate(NU)==j and f.evaluate('!!medier[p.slutmedie]'))
    v,_=lav(f,'slut.mp4');n=round((f.evaluate('plan(p).dele.at(-1).fra')+2)*25);px=np.array(f.evaluate("n=>{let c=new OffscreenCanvas(1080,1920),x=c.getContext('2d');tegn(x,p,n/25,medier);let d=x.getImageData(0,0,1080,1920).data,u=[];for(let i=0;i<d.length;i+=4*997)u.push(d[i],d[i+1],d[i+2]);return u}",n)).reshape(-1,3);ok('videoen har det nye slutbillede',np.abs(billede(v,n).reshape(-1,3)[::997]-px).mean()<4)
    f.evaluate('nu=0');f.click('#spil');vent(f,'afspil&&nu>1');f.click('#spil');ok('afspilning viser scenens panel',f.is_visible('#scene'));f.click('[data-k=slut]');f.click('#fjernslut');ok('slutbilledet kan fjernes og sættes ind igen',f.evaluate('!p.stil.slut&&!slutvalgt&&plan(p).dele.length==5'));f.click('[data-k=slut]');ok('slutbilledet er tilbage',f.evaluate('p.stil.slut&&slutvalgt'));ok('ingen fejl i konsollen, slutbillede',not f.fejl,f.fejl)
    # ---- Fordel klip, og sluk for lyden
    f=ny(b);f.fill('[data-s=manus]','Kort\nEn noget længere linje, som tager mere tid at læse\nTAL: 7 | Syv ting\nSlut her');f.click('#delop');ind(f,'rampe.mov');vent(f,'p.scener[0].medie');f.click('#lydfil') if False else None
    f.evaluate('vaelgScene(1)');f.evaluate("lydtil='speak'");f.set_input_files('#flyd',str(UD/'tone0.wav'));vent(f,'p.scener[1].speak');f.evaluate('vaelgScene(0)');f.click('#fordelk');KLIK(f,2);VENTETID(f)
    r=f.evaluate("plan(p).dele.slice(0,4).map(d=>[d.fort,d.kf,d.til-d.fra])");ok('hele klippet bliver delt over alle scener',[x[0] for x in r]==[False,True,True,True] and abs(sum(x[2] for x in r)-10)<.02 and all(abs(r[i+1][1]-r[i][1]-r[i][2])<.01 for i in range(3)),r);ok('scenen med speak får plads til den',r[1][2]>=f.evaluate('mindst(p.scener[1])'))
    v,_=lav(f,'fordelt.mp4');s=lyd(v);x=billede(v,245)[900,:,0];u=[]
    for T in(1,r[2][1]+.5,9.5):
        w=s[int((T-.05)*48000):int((T+.05)*48000)];X=np.abs(np.fft.rfft(w*np.hanning(len(w)),48000));u.append(round(float(np.argmax(X)-(300+100*T)),1))
    ok('lyden følger klippet hele vejen',max(map(abs,u))<12,u);f.evaluate("p.scener[1].speak=null;aendret()");f.evaluate('vaelgScene(0)');f.check('[data-s=klipstum]');v,_=lav(f,'stum.mp4');ok('lyden kan slås fra på alle klip',float(np.abs(lyd(v)).max())<.001);ok('valget bliver gemt',f.evaluate('tjek(JSON.parse(JSON.stringify(p))).klipstum'))
    f.fill('[data-c="klip.til"]','3');f.click('#fordelk');KLIK(f,2);f.wait_for_selector('#msg:not([hidden])');ok('for kort klip: læsetid bevares, og appen siger til','kortere' in f.inner_text('#msg') and f.evaluate('plan(p).dele.slice(0,4).every(d=>d.til-d.fra>=1)'));f.click('#msg button')
    f.set_input_files('#fmedie',[]);f.evaluate("vaelgScene(3)");f.set_input_files('#fmedie',str(UD/'liggende.jpg'));vent(f,"p.filer[p.scener[3].medie].slags=='billede'");f.evaluate("p.scener[1].medie='';p.scener[2].medie='';aendret();vaelgScene(0)");f.click('#fordelk');ok('scener med andre billeder bliver nævnt','Scene 4' in f.inner_text('#sp2'));KLIK(f,2);VENTETID(f);ok('kan nøjes med scener uden billede',f.evaluate("p.scener.map(s=>s.medie==p.scener[0].medie)")==[True,True,True,False]);f.click('#undo');ok('Fortryd ophæver hele fordelingen',f.evaluate("!p.scener[1].medie&&!p.scener[2].medie"));ok('ingen fejl i konsollen, fordeling',not f.fejl,f.fejl)
    # ---- Del klip op. Fem optagelser med bevægelse, ét blitzglimt og tale med pauser. Sande skift: 4, 7, 12 og 16 sekunder
    K=['testsrc2=s=640x360:r=30:d=4','mandelbrot=s=640x360:r=30,trim=duration=3','testsrc=s=640x360:r=30:d=5','life=s=640x360:r=30:mold=10:life_color=#dddd55:death_color=#552222:ratio=0.3,trim=duration=4','gradients=s=640x360:r=30:d=4:speed=0.05:c0=red:c1=blue']
    ff(*[z for k in K for z in('-f','lavfi','-i',k)],'-f','lavfi','-i',"aevalsrc=0.25*sin(2*PI*180*t)*(0.6+0.4*sin(2*PI*4*t))*(1-between(t\\,2\\,2.6)-between(t\\,5.2\\,6)-between(t\\,9\\,9.9)-between(t\\,14\\,14.5)-between(t\\,18\\,18.6))+0.002*random(0):s=48000:d=20",'-filter_complex',''.join(f'[{i}]format=yuv420p,setsar=1,setpts=PTS-STARTPTS[v{i}];' for i in range(5))+'[v0][v1][v2][v3][v4]concat=n=5:v=1,eq=brightness=0.6:enable=between(t\\,10\\,10.07)[v]','-map','[v]','-map','5','-t',20,'-c:v','libx264','-pix_fmt','yuv420p','-c:a','aac',UD/'optagelser.mp4')
    f=ny(b);ind(f,'optagelser.mp4');vent(f,'p.scener.length==1');r=f.evaluate('analyser(medier[p.scener[0].medie]).then(a=>[a.skift,a.pauser.map(x=>x.t)])')
    ok('alle fire sceneskift findes præcist, uden blitz og bevægelse',len(r[0])==4 and max(abs(a-c) for a,c in zip(r[0],(4,7,12,16)))<.035,r[0]);ok('alle fem talepauser findes',len(r[1])==5 and max(abs(a-c) for a,c in zip(r[1],(2.3,5.6,9.45,14.25,18.3)))<.08,r[1])
    f.click('#delk');f.wait_for_selector('#dres:not([hidden])');ok('forslaget vises med billeder',f.locator('#dliste li').count()==f.evaluate('deler.snit.length')-1>=3);f.screenshot(path=UD/'del.png')
    f.uncheck('#dpau');f.evaluate("$('dn').value=5;$('dn').dispatchEvent(new Event('input'))");ok('kun skift i billedet giver fem scener',f.evaluate('deler.snit.length')==6,f.evaluate('deler.snit'));f.click('#dok');VENTETID(f);r=f.evaluate('plan(p).dele.filter(d=>!d.slut).map(d=>[d.fort,d.kf,d.til-d.fra])');ok('klippet er delt uden huller',len(r)==5 and max(abs(x[1]-c) for x,c in zip(r,(0,4,7,12,16)))<.045 and abs(sum(x[2] for x in r)-20)<.05,r)
    j=f.evaluate(NU);v,_=lav(f,'delt.mp4');D=f.evaluate('plan(p).dele.map(d=>d.fra)');u=[np.abs(billede(v,round(x*25))-billede(v,round(x*25)-1)).mean() for x in D[1:5]];w=[np.abs(billede(v,round(x*25)+1)-billede(v,round(x*25))).mean() for x in D[1:5]];ok('hver scene begynder på det rigtige billede',all(a>20 and a>2*c for a,c in zip(u,w)),([round(float(x)) for x in u],[round(float(x)) for x in w]))
    f.fill('[data-s=manus]','Første tekst\nAnden tekst');f.click('#delop');ok('manuskriptet fylder scenerne og sletter ikke dem uden tekst',f.evaluate('p.scener.map(s=>s.tekst)')==['Første tekst','Anden tekst','','',''] and not f.evaluate("$('spoerg').open"))
    f.evaluate('vaelgScene(3)');f.click('#delk');f.wait_for_selector('#dres:not([hidden])');f.evaluate("$('dn').value=$('dn').min;$('dn').dispatchEvent(new Event('input'))");f.click('#dok');VENTETID(f);ok('kan deles om og beholder teksterne',f.evaluate('p.scener.map(s=>s.tekst)')==['Første tekst','Anden tekst'],f.evaluate('p.scener.length'));f.click('#undo');ok('Fortryd bringer opdelingen tilbage',f.evaluate('p.scener.length')==5)
    f=ny(b);ind(f,'telefon.mov');vent(f,'p.scener.length==1');ok('drejede klip vender rigtigt i forslaget',f.evaluate("analyser(medier[p.scener[0].medie]).then(a=>{let m=a.mini[1].b,c=new OffscreenCanvas(10,10),x=c.getContext('2d');x.drawImage(m,0,0,10,10);let o=x.getImageData(5,1,1,1).data,n=x.getImageData(5,8,1,1).data;return o[0]>o[2]&&n[2]>n[0]})"))
    f=ny(b);ind(f,'rampe.mov');vent(f,'p.scener.length==1');f.click('#delk');f.wait_for_selector('#dres:not([hidden])');ok('uden skift og pauser: lige store stykker med advarsel',f.evaluate('deler.lige') and 'lige store' in f.inner_text('#dnote'));f.click('#dluk');ok('Annullér ændrer intet',f.evaluate('p.scener.length')==1)
    f.fill('[data-s=manus]','A\nB\nC');f.click('#delop');ok('manuskript efter klip',f.evaluate('p.scener.length')==3);f.click('#delk');f.wait_for_selector('#dres:not([hidden])');f.evaluate("$('dn').value=3;$('dn').dispatchEvent(new Event('input'))");f.click('#dok');VENTETID(f);ok('stykkerne lægges i de scener, der mangler billede',f.evaluate("p.scener.map(s=>s.tekst+(s.medie==p.scener[0].medie))")==['Atrue','Btrue','Ctrue']);ok('ingen fejl i konsollen, opdeling',not f.fejl,f.fejl)
    # ---- Fælles varighed
    f=ny(b);f.click('#eks');vent(f,'p.scener.length==5');L="plan(p).dele.filter(d=>!d.slut).map(d=>Math.round((d.til-d.fra)*100)/100)";o=f.evaluate(L);f.evaluate("lydtil='speak'");f.set_input_files('#flyd',str(UD/'tone0.wav'));vent(f,'p.scener[0].speak');f.evaluate("p.scener[1].varighed=9;aendret()")
    ok('appen viser, hvor mange scener der har egen varighed',f.inner_text('#finfo').startswith('1 '));f.fill('#stdsek','2');f.press('#stdsek','Tab');u=f.evaluate(L);ok('fælles varighed gælder alle, men skærer ikke speak af',u[1:]==[2,2,2,2] and u[0]>=f.evaluate('mindst(p.scener[0])')-.001>2,u)
    f.evaluate('vaelgScene(2)');f.fill('[data-c=varighed]','5');ok('en scene kan afvige bagefter',f.evaluate(L)[2]==5);ok('fælles varighed bliver gemt',f.evaluate('tjek(JSON.parse(JSON.stringify(p))).stdsek')==2);f.click('#fnul');ok('nulstil giver beregnet varighed igen',f.evaluate(L)[1:]==o[1:]);f.click('#undo');ok('Fortryd fælles varighed',f.evaluate(L)[2]==5);ok('ingen fejl i konsollen, varighed',not f.fejl,f.fejl)
    # ---- Video som type
    f=ny(b);ind(f,'klip.mp4','liggende.jpg');vent(f,'p.scener.length==2');V="[...document.querySelectorAll('[data-m=art] option')].map(o=>o.textContent)"
    f.evaluate('vaelgScene(0)');ok('klip får typen Video fra start',f.evaluate(V)==['Video','Arkivvideo','Illustration','Grafik'] and f.input_value('[data-m=art]')=='video');f.select_option('[data-m=art]','arkivvideo');f.evaluate('vaelgScene(1)');ok('fotos har fototyper',f.evaluate(V)==['Foto','Arkivfoto','Illustration','Grafik'] and f.input_value('[data-m=art]')=='foto')
    f.click('[data-ui=en]');ok('typerne følger appens sprog',f.evaluate(V)[1]=='File photo');f.evaluate('vaelgScene(0)');ok('valgt type huskes',f.evaluate(V)[1]=='File video' and f.input_value('[data-m=art]')=='arkivvideo')
    r=f.evaluate("(()=>{let k=p.scener[0].medie;return['foto','arkiv','illu','arkivvideo'].map(a=>{let q=JSON.parse(JSON.stringify(p));q.filer[k].art=a;return tjek(q).filer[k].art})})()");ok('klip fra ældre projekter skifter fra foto til video',r==['video','arkivvideo','illu','arkivvideo'],r);ok('ingen fejl i konsollen, typer',not f.fejl,f.fejl)
    # ---- Skabeloner, tekstbevægelser og sceneskift
    f=ny(b);f.click('#eks');vent(f,'p.scener.length==5');f.evaluate("p.stil.felt='#ffee88';p.titel='Bev';aendret();vaelgScene(1)");f.click('#dskab summary');vent(f,"document.querySelectorAll('[data-sk]').length==9");ok('ni skabeloner, og den aktuelle er markeret',f.evaluate("[...document.querySelectorAll('[data-sk][aria-pressed=true]')].map(b=>b.dataset.sk).join()")=='klassisk')
    H="(q,T,w=270)=>{let F=FORMAT[q.format],c=new OffscreenCanvas(w,Math.round(w*F.h/F.w)),x=c.getContext('2d',{willReadFrequently:true});tegn(x,q,T,medier);return x.getImageData(0,0,c.width,c.height).data}";AF="(a,b)=>{let s=0;for(let i=0;i<a.length;i++)s+=Math.abs(a[i]-b[i]);return s/a.length}"
    r=f.evaluate("()=>{let H="+H+",d=plan(p).dele[1],T=d.fra+(d.til-d.fra)*.6;return Object.keys(SKABELONER).map(k=>H(medSkabelon(p,k),T).reduce((a,v,i)=>(a*31+v*(i%97+1))%1e9,7))}");ok('skabelonerne ser forskellige ud',len(set(r))==9)
    f.click('[data-sk=delt]');ok('skabelon bevarer farver og indhold',f.evaluate("p.stil.felt=='#ffee88'&&p.stil.tekststil=='panel'&&p.scener.length==5"));ok('skabelonen bliver gemt',f.evaluate("(()=>{let S=o=>JSON.stringify(Object.entries(o).sort());return S(tjek(JSON.parse(JSON.stringify(p))).stil)==S(p.stil)})()"))
    r=f.evaluate("()=>{let H="+H+",A="+AF+",d=plan(p).dele[1],ud={};for(let ts of TEKSTSTILE)for(let an of ANIM){let q=structuredClone(p);q.stil.tekststil=ts;q.stil.tekstanim=an;q.stil.overgang='klip';let s=structuredClone(q);s.stil.tekstanim='ingen';let L=d.til-d.fra,V=x=>A(H(q,d.fra+x),H(s,d.fra+x));ud[ts+' '+an]=[V(.04),V(Math.max(L*.5,1.2))]}return ud}")
    ok('alle bevægelser ender med det færdige udtryk',all(v[1]<.05 for v in r.values()),{k:v for k,v in r.items() if v[1]>=.05});ok('alle bevægelser er i gang fra begyndelsen',all(v[0]>.2 for k,v in r.items() if not k.endswith('ingen')),{k:v for k,v in r.items() if v[0]<=.2 and not k.endswith('ingen')})
    r=f.evaluate("()=>{let ud=[];for(let an of['ord','skriv'])for(let L of[1,2.5,8])for(let n of[1,9,40]){let l=[Array(n).fill('ordet').join(' ')],q=structuredClone(p),f=0,ok=true;q.stil.tekstanim=an;for(let t=0;t<=L*.46;t+=.02){let x=fremme(q,l,t,L);if(x<f)ok=false;f=x}ud.push(ok&&fremme(q,l,L*.451,L)==Infinity)}return ud}");ok('ord for ord og skrivemaskine når altid at blive færdige',all(r),r)
    r=f.evaluate("()=>{let H="+H+",A="+AF+",q=structuredClone(p),D=plan(q).dele;q.stil.tekststil='kasse';Object.values(q.filer).forEach(x=>x.kredit='');q.stil.tekstud=true;q.stil.overgang='klip';let s=structuredClone(q);s.scener.forEach(x=>{x.vis=false;x.varighed=0});let d=D[1];s.scener[1].varighed=d.til-d.fra;s.scener[0].varighed=D[0].til-D[0].fra;let e=plan(q).dele[1].til-.004;return[A(H(q,e),H(s,e)),A(H(q,e-.6),H(s,e-.6))]}");ok('teksten kan tone ud igen',r[0]<.8 and r[1]>3,r)
    r=f.evaluate("()=>{let H="+H+",A="+AF+",d=plan(p).dele[1],ud={};for(let o of SKIFT){let q=structuredClone(p);q.stil.tekststil='kasse';q.stil.overgang=o;let k=structuredClone(q);k.stil.overgang='klip';ud[o]=[A(H(q,d.fra+.2),H(k,d.fra+.2)),A(H(q,d.fra+.42),H(k,d.fra+.42))]}return ud}");ok('fem sceneskift er forskellige fra et klip og slutter rent',all(v[0]>2 for k,v in r.items() if k!='klip') and len({round(v[0],2) for v in r.values()})==6 and all(v[1]<.01 for v in r.values()),r)
    r=f.evaluate("()=>{let ud=[],q=structuredClone(p),LT='En meget lang linje, som fylder mere end de fleste andre linjer i et manuskript, fordi den bliver ved og ved uden at stoppe';for(let f in FORMAT)for(let z of[.7,1,1.4])for(let x of['Kort',LT])for(let i of[0,1]){q.format=f;q.stil.tekststil='panel';q.stil.skala=z;q.scener[i].tekst=x;q.scener[i].slags='normal';let a=felt(maaler,q,i),A=flade(q,q.scener[i]),F=FORMAT[f];if(A.x?a.L+a.b>A.x:a.y<A.h)ud.push([f,z,i,x.slice(0,5),a.L,a.b,a.y,A])}return ud}");ok('ved delt skærm ligger teksten aldrig oven i billedet',not r,r[:3])
    f.set_input_files('#fmedie',[]);f.evaluate('vaelgScene(1)');f.set_input_files('#fmedie',str(UD/'klip.mp4'));vent(f,"p.filer[p.scener[1].medie].slags=='klip'");f.evaluate("Object.assign(p.stil,{overgang:'skub',tekstanim:'ord',tekstud:true});aendret()");v,_=lav(f,'bev.mp4');n=round((f.evaluate('plan(p).dele[1].fra')+.2)*25);px=np.array(f.evaluate("async n=>{let c=new OffscreenCanvas(1080,1920),x=c.getContext('2d'),L=new Map;tegn(x,p,n/25,medier,await klipnu(p,n/25,L));await lukL(L);let d=x.getImageData(0,0,1080,1920).data,u=[];for(let i=0;i<d.length;i+=4*997)u.push(d[i],d[i+1],d[i+2]);return u}",n)).reshape(-1,3);ok('videoen har bevægelserne, også midt i et skift med klip',np.abs(billede(v,n).reshape(-1,3)[::997]-px).mean()<6,round(float(np.abs(billede(v,n).reshape(-1,3)[::997]-px).mean()),2))
    f.evaluate('vaelgScene(1)');f.click('#dbev summary');f.click('#sebev');vent(f,'afspil&&nu>plan(p).dele[1].fra');vent(f,'!afspil');ok('Se bevægelsen standser i samme scene',f.evaluate('valgt')==1 and not f.evaluate('slutvalgt'));f.click('[data-ui=en]');ok('skabelonerne er på engelsk','Split screen' in f.inner_text('#skabeloner'));ok('ingen fejl i konsollen, skabeloner',not f.fejl,f.fejl)
    # ---- Alle formater og layout som fil
    f=ny(b);f.click('#eks');vent(f,'p.scener.length==5');f.evaluate("p.scener.length=2;p.scener.forEach(s=>s.varighed=1.5);p.titel='Tre på én gang';aendret()");h=[];f.on('download',lambda d:h.append(d));f.click('#lavalle');f.wait_for_selector('#spoerg[open]',timeout=280000);VENTETID(f)
    r=[]
    for d in h[:3]:d.save_as(UD/d.suggested_filename);x=probe(UD/d.suggested_filename)['streams'];r.append([(y['width'],y['height']) for y in x if y['codec_type']=='video'][0])
    ok('tre videoer i tre formater',sorted(r)==[(1080,1080),(1080,1920),(1920,1080)] and len({d.suggested_filename for d in h})==3,[d.suggested_filename for d in h]);ok('projektets format er uændret',f.evaluate('p.format')=='9:16');KLIK(f,2);VENTETID(f);ok('en video kan hentes igen',len(h)==4 and h[3].suggested_filename==h[1].suggested_filename);KLIK(f,4)
    f.evaluate("p.scener[0].tekst='Meget lang tekst '.repeat(18).trim();aendret()");f.click('#lavalle');ok('for lang tekst nævnes med format','(' in f.inner_text('#liste') and '1:1' in f.inner_text('#liste'),f.inner_text('#liste'));KLIK(f,1)
    f.set_input_files('#flogo',str(UD/'logo.svg'));vent(f,'p.stil.logo');f.set_input_files('#ffont',ttf);vent(f,"p.stil.font=='egen'");f.evaluate("Object.assign(p.stil,{felt:'#ddeeff',layout:{'9:16':{tekst:{x:.1,y:.2,ah:'v',av:'t'}}}});p.kredit='Video: Anna And';p.slutlinje='avisen.dk';aendret()");f.click('#layout');f.fill('#laynavn','Avisens stil')
    with f.expect_download() as d:f.click('#gemlayf')
    ok('layoutfilens navn',d.value.suggested_filename=='avisens-stil.videolayout');d.value.save_as(UD/'a.videolayout');z=zipfile.ZipFile(UD/'a.videolayout');ok('layoutfilen har logo og skrift, men ikke kredit eller tekst',len(z.namelist())==3 and b'Anna And' not in z.read('layout.json') and b'Meget lang' not in z.read('layout.json'))
    u=ny(b);u.click('#eks');vent(u,'p.scener.length==5');u.evaluate("p.kredit='Video: Kollega';aendret()");u.set_input_files('#flay',str(UD/'a.videolayout'));vent(u,"p.stil.felt=='#ddeeff'");ok('kollegaen får layoutet og beholder egen kredit og indhold',u.evaluate("p.kredit=='Video: Kollega'&&p.slutlinje=='avisen.dk'&&!!medier[p.stil.logo]&&!!medier[p.stil.fontfil]&&p.scener.length==5&&layouts.length==1&&p.stil.layout['9:16'].tekst.y==.2"))
    VENTETID(u);aabn(u);ok('delt layout overlever genindlæsning',u.evaluate("layouts[0].navn=='Avisens stil'&&!!medier[p.stil.fontfil]"));u.set_input_files('#flay',str(UD/'a.videolayout'));vent(u,'layouts.length==2');ok('samme navn overskriver ikke',u.evaluate("layouts[1].navn")=='Avisens stil 2')
    u.set_input_files('#flay',str(UD/'p.videoprojekt'));u.wait_for_selector('#msg:not([hidden])');ok('et projekt er ikke et layout','ikke et layout' in u.inner_text('#msg'));u.click('#msg button');u.set_input_files('#fproj',str(UD/'a.videolayout'));u.wait_for_selector('#msg:not([hidden])');ok('et layout er ikke et projekt',u.evaluate('p.scener.length')==5);ok('ingen fejl i konsollen, formater og layoutfil',not f.fejl and not u.fejl,f.fejl+u.fejl)
    # ---- Streg til og fra
    f=ny(b);f.click('#eks');vent(f,'p.scener.length==5');r=f.evaluate("()=>{let ud={};for(let k of[...TEKSTSTILE,'tal','citat','skilt']){let q=structuredClone(p),s=q.scener[1];q.scener=[q.scener[0],s];q.filer={};s.medie='';q.scener[0].medie='';q.stil.accent='#ff00ff';if(TEKSTSTILE.includes(k))q.stil.tekststil=k;else if(k=='skilt'){s.vis=false;s.navn='Mette'}else{s.slags=k;s.ekstra='7';s.navn='Mette'}let n=v=>{q.stil.streg=v;let c=new OffscreenCanvas(270,480),x=c.getContext('2d',{willReadFrequently:true});tegn(x,q,plan(q).dele[1].fra+1.6,{});let d=x.getImageData(0,0,270,480).data,m=0;for(let i=0;i<d.length;i+=4)if(d[i]>240&&d[i+1]<20&&d[i+2]>240)m++;return m};ud[k]=[n(true),n(false)]}return ud}")
    ok('stregen kan slås fra i alle stile, der har en',all(r[k][0]>20 and r[k][1]==0 for k in('kasse','ren','bjaelke','panel','tal','skilt')) and r['citat'][1]<r['citat'][0] and r['farve'][0]==r['farve'][1],r);f.uncheck('[data-s="stil.streg"]');f.click('#dskab summary');f.click('[data-sk=dokumentar]');ok('en skabelon tænder ikke stregen igen',f.evaluate('p.stil.streg')==False and not f.is_checked('[data-s="stil.streg"]'));ok('ingen fejl i konsollen, streg',not f.fejl,f.fejl)
    # ---- AI-klienter
    f=ny(b);f.context.grant_permissions(['clipboard-read','clipboard-write']);f.fill('[data-s=artikel]','Artiklens tekst.\n\nAndet afsnit.');n=[]
    for k in('chatgpt','claude','gemini','copilot','perplexity','mistral'):f.select_option('#ai',k);f.click('#prompt');VENTETID(f);n.append(f.evaluate('navigator.clipboard.readText()'))
    ok('seks klienter får hver sin prompt med hele artiklen',len(set(n))==6 and all(x.endswith('ARTIKEL:\nArtiklens tekst.\n\nAndet afsnit.') and 'kodeblok' in x for x in n) and 'Perplexity' not in n[0]);aabn(f);ok('valget af klient bliver husket',f.input_value('#ai')=='mistral')
    ok('svar i kodeblok med kildenumre bliver renset',f.evaluate(r"rens('Her er manuskriptet:\n```text\nHavnen åbner igen [1]\nTAL: 120 | både【4†kilde】\n```\nSig til, hvis du vil have mere!')")==['Havnen åbner igen','TAL: 120 | både']);ok('ingen fejl i konsollen, AI',not f.fejl,f.fejl)
    # ---- Undertekster
    x=q.evaluate('srt(p)');ok('SRT',re.match(r'1\r\n00:00:00,000 --> 00:00:0\d,\d{3}\r\nScene 1 in English\r\n',x) is not None and x.count('-->')==6)
    # ---- Optagelse og afspilning
    g=ny(b);g.fill('[data-s=manus]','Hallo\nVerden');g.click('#delop');g.click('#optag');g.click('#ostart');vent(g,"optager?.state=='recording'");g.wait_for_timeout(2500);g.click('#ostart');vent(g,'p.scener[0].speak&&!optager');ok('optagelse af speak',g.evaluate('p.scener[0].speak.sek')>1,g.evaluate('p.scener[0].speak'));g.click('#oluk')
    g.evaluate('nu=0');g.click('#spil');g.wait_for_timeout(1800);n=g.evaluate('nu');g.click('#spil');ok('afspilning følger uret',.8<n<2.2,round(n,2))
    # ---- Tekst: intet må blive skåret af
    r=g.evaluate('''()=>{let ud=[],q=structuredClone(p),T=['Æblegrød på Ærø er én café værd','Speciallægepraksisplanlægningsstabiliseringsperiode er et langt ord','Å '.repeat(150).trim(),'Kort','En meget lang linje, som fylder mere end de fleste andre linjer i et manuskript, fordi den bliver ved og ved uden at stoppe, og som derfor skal gøres mindre for at kunne være på skærmen i alle formater'];
      for(let f in FORMAT)for(let pl of['bund','midt','top'])for(let m of['','Mærkat'])for(let x of T)for(let ts of TEKSTSTILE)for(let z of[.7,1,1.4])for(let i of[0,1]){q.stil.tekststil=ts;q.stil.skala=z;q.format=f;q.stil.plads=pl;q.maerke=m;q.scener.forEach(s=>s.tekst=x);let a=felt(maaler,q,i),F=FORMAT[f],[ft,fs,fb]=F.fri;if(a.L+a.b>F.w*(1-fs)+1||a.y<F.h*ft-1||a.y+a.h>F.h*(1-fb)+1)ud.push([ts,z,f,pl,i,x.slice(0,20),a.g,Math.round(a.b),Math.round(a.y),Math.round(a.h)])}return ud}''');ok('teksten holder sig inden for rammen i 3.240 kombinationer',not r,r[:4])
    # ---- Annullér og lav igen
    g=ny(b);g.click('#eks');vent(g,'p.scener.length==5');g.click('#lav');vent(g,"$('bar').value>.05");g.click('#afbryd');vent(g,'!laver');ok('Annullér','annulleret' in g.inner_text('#status'));v,_=lav(g,'igen.mp4');ok('kan laves igen efter Annullér',float(probe(v)['format']['duration'])>20)
    # ---- Tastatur og mobil
    g.focus('#udsnit');f=g.evaluate('fokus(sc(),p.format)');g.keyboard.press('ArrowRight');ok('fokuspunkt med piletaster',g.evaluate('fokus(sc(),p.format)')[0]>f[0]);g.fill('#zoom','2');r=g.evaluate("(()=>{let m=medier[sc().medie],s={...sc(),bevaeg:'ingen'},a=ramme(m,s,p,0),b=ramme(m,{...s,zoom:{}},p,0);return[a.w/b.w,a.x<=0,a.x+a.w>=1080,a.y<=0,a.y+a.h>=1920]})()");ok('zoom beskærer og dækker stadig rammen',abs(r[0]-2)<.01 and all(r[1:]),r)
    g.focus('#udsnit');g.keyboard.press('+');ok('zoom med tastatur',abs(g.evaluate("sc().zoom['9:16']")-2.1)<.01);g.click('[data-f="1:1"]');ok('hvert format har sin egen zoom',g.input_value('#zoom')=='1');g.click('[data-f="9:16"]')
    r=g.evaluate("(()=>{let q=tjek(JSON.parse(JSON.stringify(p))),x=JSON.parse(JSON.stringify(p));x.scener.forEach(s=>delete s.zoom);return[q.scener[valgt].zoom['9:16'],Object.keys(tjek(x).scener[0].zoom).length]})()");ok('zoom bliver gemt, og projekter fra 1.0 kan åbnes',r==[2.1,0],r)
    a=g.evaluate('p.scener.map(s=>s.id)');g.evaluate("document.querySelector('[data-k=frem0]').focus()");g.keyboard.press('Enter');ok('scener kan flyttes med tastatur',g.evaluate('p.scener.map(s=>s.id)')[:2]==[a[1],a[0]])
    g.screenshot(path=UD/'skaerm.png');g.set_viewport_size({'width':375,'height':800});ok('ingen vandret rulning på mobil',g.evaluate('document.documentElement.scrollWidth')<=375,g.evaluate('document.documentElement.scrollWidth'));g.screenshot(path=UD/'mobil.png');g.set_viewport_size({'width':1280,'height':900})
    ok('ingen fejl i konsollen',not g.fejl,g.fejl);ok('ingen kald til andre servere',all(x.startswith(('file:','blob:','data:')) for x in g.net),[x for x in g.net if not x.startswith(('file:','blob:','data:'))])
    # ---- 90 sekunder med ti fotos og tre klip
    g=ny(b);ind(g,*(['stort.jpg']*10),'klip.mp4','telefon.mov','klip.webm');vent(g,'p.scener.length==13');saet(g,"p.scener.forEach((s,i)=>{s.tekst='Linje '+i;s.varighed=6.75})");t0=time.time();v,_=lav(g,'lang.mp4');ok('90 sekunder med ti fotos og tre klip',float(probe(v)['format']['duration'])>89,(probe(v)['format']['duration'],'lavet på',round(time.time()-t0),'s',round(v.stat().st_size/1e6),'MB'))
    ok('ingen fejl i konsollen, lang video',not g.fejl,g.fejl);b.close()
print(f'\n{antal-len(fejl)} af {antal} bestået');print('Fejl:',fejl) if fejl else None;sys.exit(bool(fejl))
