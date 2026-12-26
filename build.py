import re,json,glob,sys,math,base64,itertools,subprocess,os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
os.makedirs('dist',exist_ok=True)
import numpy as np
try:
    from scipy import stats
except Exception: stats=None
from math import *
env={'np':np,'stats':stats,'math':math,'itertools':itertools,'comb':math.comb,'factorial':math.factorial,**{k:getattr(math,k) for k in('sqrt','exp','log','log2','sin','cos','pi','gcd','floor','ceil','lcm')}}
exec(open('checks.py').read(),env) if os.path.exists('checks.py') else None
bad=[];SEC={};nq=0
def err(*a): bad.append(' '.join(map(str,a)))
def num(s):
    s=s.replace('−','-'); 
    if '/' in s: a,b=s.split('/'); return float(a)/float(b)
    return float(s)
def two(s):
    a=re.split(r'\s+~\s+',s,maxsplit=1); return [a[0].strip(),a[1].strip() if len(a)>1 else '']
for fn in sorted(glob.glob('content/*.txt')):
    cur=None;pr=None;last=None;lines=open(fn).read().split('\n');i=0
    while i<len(lines):
        L=lines[i].rstrip();i+=1
        if not L.strip() or L.startswith('//'): continue
        where=f'{fn}:{i}'
        if L.startswith('## '):
            a=[x.strip() for x in re.split(r'\s\|\s',L[3:])]
            if len(a)!=3: err(where,'title parts',L); continue
            cur={'t':[a[1],a[2]],'b':[]}
            if a[0] in SEC: err(where,'duplicate',a[0])
            SEC[a[0]]=cur;cid=a[0];pr=None;last=None;continue
        if L.startswith('?? '):
            nq+=1;pr={'q':[['p',L[3:],'']],'s':[]};cur.setdefault('pr',[]).append(pr);last=pr['q'][-1];stage='q';continue
        if L.startswith('~ '):
            if last is None: err(where,'stray vi'); continue
            if isinstance(last,tuple): last[0][last[1]]=L[2:]
            else: last[2]=L[2:]
            last=None;continue
        if L.startswith('```'):
            c=[]
            while not lines[i].startswith('```'): c.append(lines[i]);i+=1
            i+=1;b=['code','\n'.join(c)];(cur['b'] if not pr else pr['s' if stage=='s' else 'q']).append(b);last=None;continue
        if L.startswith('|'):
            rows=[L]
            while i<len(lines) and lines[i].startswith('|'): rows.append(lines[i].rstrip());i+=1
            cells=lambda r:[c.strip() for c in re.sub(r'^\||\|$','',r.strip()).split('|')]
            tv=[]
            while i<len(lines) and lines[i].startswith('~|'): tv.append(cells(lines[i][1:]));i+=1
            b=['tab',[cells(r) for r in rows]]+([tv] if tv else [])
            if tv and [len(r) for r in tv]!=[len(r) for r in b[1]]: err(where,'the Vietnamese table has another shape')
            (cur['b'] if not pr else pr['s' if stage=='s' else 'q']).append(b);last=None;continue
        if L.startswith('@fig '):
            m=re.match(r'@fig (\w+)\s*(\{.*\})?\s*$',L)
            if not m: err(where,'fig',L);continue
            cur['fig']='{sc:"%s"%s'%(m[1],','+m[2][1:] if m[2] else '}');continue
        if L.startswith('@ok '):
            a,b=L[4:].split(' ;; ');cur['okf']=a;cur['show']=b;continue
        if L.startswith('@see '): cur['see']=L[5:].split();continue
        if L.startswith('>g '): cur['goal']=[L[3:],'','',''];last=(cur['goal'],1);continue
        if L.startswith('>w '): cur['goal'][2]=L[3:];last=(cur['goal'],3);continue
        if L.startswith('>h '):
            a=two(L[3:]);cur['b'].append(['h',*a]);last=None
            if not a[1]: err(where,'heading without VI',L)
            continue
        if L.startswith('>v '):
            a=two(L[3:]);cur['b'].append(['v',*a]);last=None
            if not a[1]: err(where,'fold without VI',L)
            continue
        if L.startswith('>f '):
            cur['b'].append(['f',[two(x) for x in re.split(r'\s\|\s',L[3:])]]);last=None;continue
        if L.startswith('>q '):
            a=re.split(r'\s\|\s',L[3:]);cur['b'].append(['q',two(a[0]),[[y for z in x.split(' :: ') for y in two(z)] for x in a[1:]]]);last=None;continue
        k='p';t=L
        if L.startswith('>tip '):k,t='tip',L[5:]
        elif L.startswith('>trap '):k,t='trap',L[6:]
        elif L.startswith('#. '):k,t='li',L[3:]
        elif L.startswith('- ') and not pr:k,t='u',L[2:]
        elif re.match(r'^\$\$.*\$\$$',L):k,t='m',L[2:-2]
        if pr:
            if L.startswith('= '):
                a=[x.strip() for x in re.split(r'\s\|\s',L[2:])];stage='a'
                if len(a)<3: err(where,'answer needs value and check',L);continue
                try:
                    v=num(a[1]);w=float(eval(a[2],env))
                    tol=float(a[3]) if len(a)>3 else .004
                    if abs(v-w)>max(.0051,abs(v)*tol): err(where,'WRONG ANSWER',a[1],'computed',w)
                except Exception as e: err(where,'check failed',a[2],e);continue
                pr.setdefault('a',[]).append(two(a[0])+[v]+([tol] if len(a)>3 else []));last=None;continue
            if L[:2] in('+ ','- ') and stage!='s':
                stage='a';pr.setdefault('o',[]).append(two(L[2:])+[1 if L[0]=='+' else 0]);last=None;continue
            if L.startswith('! '): stage='s';b=['p',L[2:],''];pr['s'].append(b);last=b;continue
            b=[k,t] if k=='m' else [k,t,''];pr['s' if stage=='s' else 'q'].append(b);last=None if k=='m' else b;continue
        b=[k,t] if k=='m' else [k,t,''];cur['b'].append(b);last=None if k=='m' else b
# completeness
for id,s in SEC.items():
    def chk(bs,w):
        for b in bs:
            if b[0] in('p','li','u','tip','trap') and not b[2] and re.search(r'[A-Za-z]{3}',re.sub(r'\$[^$]*\$|`[^`]*`','',b[1])): err(id,w,'no VI:',b[1][:60])
            if b[0] in('f','q'):
                for en,vi in (b[1] if b[0]=='f' else [b[1]]+[y for x in b[2] for y in(x[:2],x[2:])]):
                    if not vi and re.search(r'[a-z]{3}',re.sub(r'\$[^$]*\$|`[^`]*`','',en)): err(id,w,'no VI in diagram:',en[:60])
                    if en.count('$')%2 or vi.count('$')%2: err(id,w,'odd $:',en[:70])
                continue
            if b[0] not in('code','tab'):
                for x in b[1:]:
                    if b[0]!='m' and re.sub(r'`[^`]*`','',x).count('$')%2: err(id,w,'odd $:',x[:70])
    chk(s['b'],'text')
    if not s['t'][1]: err(id,'title vi')
    if 'goal' in s and (not all(s['goal']) or 'okf' not in s): err(id,'goal incomplete')
    if 'okf' in s and 'goal' not in s: err(id,'ok without goal')
    for q in s.get('pr',[]):
        chk(q['q'],'q');chk(q['s'],'sol')
        if not q['s']: err(id,'no solution')
        if 'o' in q and sum(o[2] for o in q['o'])!=1: err(id,'needs exactly one right option')
        if 'o' not in q and 'a' not in q: err(id,'problem without answer')
for id,s in SEC.items():
    for b in s['b']:
        if b[0]=='code' and 'fig' in s:
            for l in b[1].split('\n'):
                if len(l)>48: err(id,'long code line: '+l)
# ---- quick-check questions: quiz/*.txt
words_in=lambda x:re.search(r'[A-Za-z]{3}',re.sub(r'\$[^$]*\$|`[^`]*`','',x))
def pair(where,x,need=True):
    x=re.sub(r'`[^`]*`',lambda m:m[0].replace('~','\x01'),x.strip());a=[z.replace('\x01','~') for z in re.split(r'\s+~\s+',x,maxsplit=1)];en=a[0];vi=a[1] if len(a)>1 else ''
    for z in(en,vi):
        if z.count('$')%2: err(where,'odd $:',z[:70])
    if vi=='=': vi=''
    elif need and not vi and words_in(en): err(where,'no VI:',en[:60])
    return [en,vi]
nqc=0;vis=lambda x:len(re.sub(r'\\[a-zA-Z]+|[${}\\`*]','',x))
for fn in sorted(glob.glob('quiz/*.txt')):
    sid=q=None;lines=open(fn).read().split('\n');i=0
    while i<len(lines):
        L=lines[i].rstrip();i+=1;where=f'{fn}:{i}'
        if not L or L.startswith('//'): continue
        if L.startswith('# '):
            sid=L[2:].strip();q=None
            if sid not in SEC: err(where,'no such lesson',sid);sid=None
            continue
        if sid is None: continue
        if L.startswith('? '): q={'s':pair(where,L[2:]),'o':[],'w':where};SEC[sid].setdefault('qc',[]).append(q);nqc+=1;continue
        if q is None: err(where,'stray line',L[:50]);continue
        if L.startswith('```'):
            c=[]
            while not lines[i].startswith('```'): c.append(lines[i]);i+=1
            i+=1;q['c']='\n'.join(c);continue
        if L.startswith('=! '):
            try:
                if not eval(L[3:],env): err(where,'QUIZ CHECK FAILS',L[3:80])
            except Exception as e: err(where,'quiz check error',L[3:80],e)
            continue
        if L[:2] in('+ ','- '):
            a=L[2:].split(' :: ')
            if len(a)!=2: err(where,'option needs a reason');continue
            q['o'].append(pair(where,a[0])+pair(where,a[1])+[1 if L[0]=='+' else 0]);continue
        err(where,'cannot read',L[:60])
for id,s in SEC.items():
    for q in s.get('qc',[]):
        w=q.pop('w');o=q['o']
        if sum(x[4] for x in o)!=1 or len(o)<3: err(w,'needs one right and two wrong options');continue
        if len({x[0] for x in o})<len(o): err(w,'same option twice')
        r=vis(next(x[0] for x in o if x[4]));z=max(vis(x[0]) for x in o if not x[4])
        if r>1.45*z+10: err(w,'the right option is much longer',r,z)
        for x in o:
            if re.search(r'\b(above|below|first|second|third|last) (option|answer|choice)',x[2]): err(w,'reason points to a position')
noq=[id for id,s in SEC.items() if 'pr' not in s and len(s.get('qc',[]))<2]
# ---- words, formulas, videos: one line each
def table(fn,n):
    if not os.path.exists(fn): return
    for i,L in enumerate(open(fn)):
        L=L.rstrip('\n')
        if not L.strip() or L.startswith('//'): continue
        a=[x.strip() for x in re.split(r'\s\|\s',L)]
        if len(a)!=n: err(f'{fn}:{i+1}','has',len(a),'parts, not',n,L[:60]);continue
        yield f'{fn}:{i+1}',a
WORDS=[];FORM=[]
for w,(t,v,en,vi,at,x) in table('content/words.list',6):
    if at not in SEC: err(w,'no such lesson',at)
    for z in(t,v,en,vi):
        if z.count('$')%2: err(w,'odd $')
    WORDS.append([t,v,en,vi,at,x if x!='-' else ''])
    if at in SEC:
        tx=re.sub(r'\$[^$]*\$','',json.dumps([SEC[at]['t'][0],[b[1] for b in SEC[at]['b']],SEC[at].get('goal',['','',''])[0:3:2]],ensure_ascii=False))
        if not re.search(r'(?<![\w-])(?:'+(x if x!='-' else re.escape(t.split()[0]))+r')',tx,re.I): err(w,'the lesson',at,'never says',t)
WORDS.sort(key=lambda a:a[0].lower())
if len({a[0].lower() for a in WORDS})<len(WORDS): err('words','the same word twice')
for w,(at,f,en,vi) in table('content/formulas.list',4):
    if at not in SEC: err(w,'no such lesson',at)
    if f[0]=='`':
        f=f.replace('⏎','\n')
        for l in f.strip('`').split('\n'):
            if len(l)>50: err(w,'long code line',l)
    FORM.append([at,f,en,vi])
for w,(at,ch,t,u) in table('content/videos.list',4):
    if at not in SEC: err(w,'no such lesson',at);continue
    if not u.startswith('https://'): err(w,'bad link')
    SEC[at].setdefault('vid',[]).append([ch,t,u])
for w,(c,ids,x) in table('content/refs.list',3):
    for i in ids.split():
        if i not in SEC: err(w,'no such lesson',i);continue
        if c in SEC[i].setdefault('rf',{}): err(w,'twice',i)
        SEC[i]['rf'][c]=x
js='const SEC={\n'
for id,s in SEC.items():
    d={k:v for k,v in s.items() if k not in('fig','okf','show')}
    x=json.dumps(d,ensure_ascii=False)[1:-1]
    if 'fig' in s: x+=',fig:'+s['fig']
    if 'okf' in s: x+=',okf:(v,o)=>'+s['okf']+',show:'+s['show']
    js+=json.dumps(id)+':{'+x+'},\n'
js+='};\n'+open('content/courses.js').read()
js+='\nconst WORDS='+json.dumps(WORDS,ensure_ascii=False)+';\nconst FORM='+json.dumps(FORM,ensure_ascii=False)+';\n'
nm='node_modules/';b64=lambda p:base64.b64encode(open(p,'rb').read()).decode()
css=open(nm+'katex/dist/katex.min.css').read();keep=['Main-Regular','Main-Bold','Main-Italic','Math-Italic','Math-BoldItalic','Size1','Size2','Size3','Size4','AMS','Caligraphic-Regular']
def ff(m):
    s=m[0];w=re.search(r'fonts/(KaTeX_[\w-]+)\.woff2',s)[1]
    if not any(k in w for k in keep): return ''
    return re.sub(r'src:.*?(?=[;}])',f'src:url(data:font/woff2;base64,{b64(nm+"katex/dist/fonts/"+w+".woff2")}) format("woff2")',s,count=1)
css=re.sub(r'@font-face\{.*?\}',ff,css,flags=re.S);F=nm+'@fontsource-variable/instrument-sans/files/instrument-sans-'
UR={'latin':'U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD','latin-ext':'U+0100-02BA,U+02BD-02C5,U+02C7-02CC,U+02CE-02D7,U+02DD-02FF,U+0304,U+0308,U+0329,U+1D00-1DBF,U+1E00-1E9F,U+1EF2-1EFF,U+2020,U+20A0-20AB,U+20AD-20C0,U+2113,U+2C60-2C7F,U+A720-A7FF'}
for sub in('latin','latin-ext'):
    for st in('normal','italic'):
        p=f'{F}{sub}-wght-{st}.woff2'
        if os.path.exists(p) and not(sub=='latin-ext' and st=='italic'): css+=f'@font-face{{font-family:"Instrument Sans Variable";font-style:{st};font-weight:400 700;unicode-range:{UR[sub]};src:url(data:font/woff2;base64,{b64(p)}) format("woff2")}}'
V='node_modules/@fontsource/be-vietnam-pro/files/be-vietnam-pro-'
VR={'vietnamese':'U+0102-0103,U+0110-0111,U+0128-0129,U+0168-0169,U+01A0-01A1,U+01AF-01B0,U+0300-0301,U+0303-0304,U+0308-0309,U+0323,U+0329,U+1EA0-1EF9,U+20AB','latin':UR['latin']}
for sub in('vietnamese','latin'):
    for w in(400,600): css+=f'@font-face{{font-family:"Be Vietnam Pro";font-weight:{w};unicode-range:{VR[sub]};src:url(data:font/woff2;base64,{b64(f"{V}{sub}-{w}-normal.woff2")}) format("woff2")}}'
rd=lambda p:open(p).read()
eng=rd('src/helpers.js')+rd('src/engine_a.js').replace('/*KIT*/',rd('src/kit.js'))+rd('src/engine_b.js')+rd('src/drills.js')+rd('src/engine_c.js')+rd('src/start.js')
sc=''.join(rd(p)+'\n' for p in sorted(glob.glob('src/scenes*.js')))
open('dist/_content.js','w').write(sc+js+rd('src/drills.js')+'\nif(typeof module!=="undefined")module.exports={SEC,COURSES,SCENES,WORDS,FORM,DRILLS};')
r=subprocess.run(['node','lint.js'],capture_output=True,text=True)
if r.stdout.strip() or r.returncode: bad+= (r.stdout+r.stderr[-1500:]).strip().split('\n')
h=rd('src/page.html')
kj=rd(nm+'katex/dist/katex.min.js').replace('</script','<\\/script')
for k,v in(('/*FONTS*/',css),('/*STYLE*/',rd('src/style.css')),('/*KATEX*/',kj),('/*SCENES*/',sc),('/*CONTENT*/',js.replace('</script','<\\/script')),('/*ENGINE*/',eng)): h=h.replace(k,v)
import hashlib
ver=hashlib.sha1(h.encode()).hexdigest()[:10];h=h.replace('/*VERSION*/',ver)
for d in('dist/',''): open(d+'index.html','w').write(h);open(d+'version.txt','w').write(ver)
print(len(SEC),'sections',nq,'problems',nqc,'questions',len(WORDS),'words',len(FORM),'formulas',len(h)//1024,'KB')
if noq: print('fewer than 2 quick questions:',len(noq),' '.join(noq))
for b in bad[:60]: print(' !',b)
print(len(bad),'issues')
