#!/usr/bin/env python3
"""bMind · datos públicos para pruebas locales. Python 3.9+ y curl. Sin pip ni claves."""
import argparse
import datetime
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile

TABLES = ['page','linktarget','pagelinks','redirect','page_props']
GRAPHS = {'gl':137979773, 'pt':967100181, 'es':1169059468, 'en':11802988203}
XML = {'dict-gl':('glwiktionary',16736083), 'dict-es':('eswiktionary',89711130),
       'dict-en':('enwiktionary',1701384687), 'text-gl':('glwiki',378842476),
       'text-es':('eswiki',5272789873)}
WM = 'https://dumps.wikimedia.org/'
NLTK = 'https://raw.githubusercontent.com/nltk/nltk_data/gh-pages/packages/corpora/'
AO = 'https://abstractopedia.org/downloads/'
GAL = 'SLI_Galnet_LMF_3.0.29.tar.gz'
REPO = 'xavier-gz/SLI_Galnet'
QIDS = {'Q673661':2588616618, 'Q224055':2581820456}
FIXED = {
  'lex': [
   (NLTK+'wordnet.zip',10775600,'cbda5ea6eef7f36a97a43d4a75f85e07fccbb4f23657d27b4ccbc93e2646ab59'),
   (NLTK+'omw-1.4.zip',26634772,'3b941e664852f3297b6040236626065796a2aaf7d7f9eec8779a3beaa1096c2d')],
  'abstractopedia': [
   (AO+'encyclopedia.primes.jsonl.gz',12443580,'78c8a7a3f5e81739cd55ece5a719d30b6d5b9d7a285b485b2044e3d866d578ec'),
   (AO+'mixed_dag.nodes.jsonl',14228680,'294925495503af5668961c40a12a535359efb100a1dedc5fd2bdf5942dec7102'),
   (AO+'mixed_dag.relations.jsonl',24137594,'7d1e77b826495ef320c3e30677ba349b167f07815d37850558acc35e42a149c3')]
}
EST = {k:sum(i[1] for i in v) for k,v in FIXED.items()}
EST.update({'galnet':1900000, 'wd':2_000_000, **GRAPHS, **{k:v[1] for k,v in XML.items()}})
RESERVE = 128 * 1024**2
CURL = ['curl','--disable','--fail','--location','--proto','=https','--proto-redir','=https',
        '--max-redirs','5','--connect-timeout','20','--speed-time','90','--speed-limit','100',
        '--retry','3','--retry-delay','3','--show-error','--user-agent',
        'LocalSeedReader/0.1 (manual research download, curl)']

def need(ok,msg):
    if not ok:
        raise ValueError(msg)

def meta(url,head=False):
    args = ['--head'] if head else ['--max-filesize','16777216']
    raw = subprocess.check_output(CURL+['--silent','--max-time','90',*args,url])
    return raw.decode('utf-8','replace')

def item(group,name,url,size,kind,check,source):
    need('/' not in name and 0 < size < 150_000_000_000,'Tamaño o nombre inesperado')
    return dict(group=group,name=name,url=url,size=size,kind=kind,check=check,source=source)

def wm(group):
    if group in GRAPHS:
        db, tails = group+'wiki', [t+'.sql.gz' for t in TABLES]
    else:
        db, tails = XML[group][0], ['pages-articles.xml.bz2']
    base = WM+db+'/'
    manifest = base+'latest/'+db+'-latest-sha1sums.txt'
    text = meta(manifest)
    # Wikimedia publica los nombres con fecha también en el manifiesto latest.
    pattern = r'(?mi)^([0-9a-f]{40})[ \t]+\*?'+db+r'-(\d{8})-([^\s]+)[ \t]*\r?$'
    found = [(h.lower(),d,t) for h,d,t in re.findall(pattern,text) if t in tails]
    dates = {d for h,d,t in found}
    need(len(dates)==1 and len(found)==len(tails) and {t for h,d,t in found}==set(tails),
         'Manifiesto incompleto o mezclado. Reintenta más tarde. '+manifest)
    date = dates.pop()
    folder = base+date+'/'
    hashes = {t:h for h,d,t in found}
    try:
        index = meta(folder)
    except subprocess.CalledProcessError:
        index = ''
    rows = []
    for tail in tails:
        name = db+'-'+date+'-'+tail
        url = folder+name
        line = next((s for s in index.splitlines() if name+'"' in s), '')
        m = re.search(r'\s(\d+)\s*$',line)
        if m:
            size = int(m[1])
        else:
            sizes = re.findall(r'(?im)^content-length:\s*(\d+)',meta(url,head=True))
            need(sizes,'Falta tamaño para '+url)
            size = int(sizes[-1])
        rows.append(item(group,name,url,size,'sha1',hashes[tail],manifest))
    return rows

def resolve(g):
    if g in FIXED:
        src = AO+'downloads.manifest.json' if g=='abstractopedia' else NLTK.split('packages/')[0]+'index.xml'
        return [item(g,url.split('/')[-1],url,n,'sha256',h,src) for url,n,h in FIXED[g]]
    if g == 'wd':
        rows = []
        for q,rev in QIDS.items():
            url = f'https://www.wikidata.org/wiki/Special:EntityData/{q}.json?revision={rev}'
            rows.append(item(g,f'{q}-{rev}.json',url,1_000_000,'revision',[q,rev],url))
        return rows
    if g == 'galnet':
        src = f'https://api.github.com/repos/{REPO}/contents/{GAL}?ref=main'
        data = json.loads(meta(src))
        need(data['name']==GAL and re.fullmatch('[0-9a-f]{40}',data['sha']) and 0<data['size']<10**7,
             'Metadatos de Galnet inesperados')
        return [item(g,GAL,f'https://raw.githubusercontent.com/{REPO}/main/{GAL}',
                     data['size'],'git-blob',data['sha'],src)]
    return wm(g)

def measure(file,row):
    n = file.stat().st_size
    kind = row['kind']
    if kind=='revision':
        need(0<n<=row['size'],'Entidad Wikidata vacía o demasiado grande')
        q,rev=row['check']
        entry=json.loads(file.read_bytes())['entities'][q]
        need(entry['id']==q and entry['lastrevid']==rev, 'Revisión de Wikidata incorrecta')
    else:
        need(n==row['size'],'Tamaño distinto en '+str(file))
    sha=hashlib.sha256()
    other=None
    if kind in ('git-blob','sha1'):
        other=hashlib.sha1(usedforsecurity=False)
        if kind=='git-blob':
            other.update(f'blob {n}\0'.encode('ascii'))
    with file.open('rb') as f:
        for chunk in iter(lambda:f.read(1024*1024),b''):
            sha.update(chunk)
            if other is not None:
                other.update(chunk)
    if kind!='revision':
        need((other or sha).hexdigest()==row['check'],'Suma incorrecta. Aparta el archivo y repite. '+str(file))
    return sha.hexdigest()

def validate_path(p):
    need(not p.is_symlink() and (not p.exists() or (p.is_file() and p.stat().st_nlink==1)),
         'Ruta especial, enlace o directorio inesperado. '+str(p))

def target(dest,mount):
    dest=Path(dest).expanduser().resolve()
    if mount:
        m=Path(mount).expanduser().resolve()
        need(m.is_mount() and m!=Path('/') and m in dest.parents,
             'El disco indicado no está montado o el destino no está dentro de él.')
    for d in [dest,*dest.parents]:
        need(not (d/'.git').exists() and d.name not in ('bmind-public-push','.git'),
             'Elige una carpeta de datos fuera del repositorio.')
    need(not dest.exists() or dest.is_dir(),'El destino debe ser un directorio.')
    return dest

def mb(n):
    return f'{n/1e6:,.2f} MB'

def disk(dest):
    root=next(p for p in [dest,*dest.parents] if p.exists())
    return shutil.disk_usage(root).free

def paths(dest,r):
    group=dest/r['group']
    need(not group.is_symlink() and not (group/'.git').exists(),'Carpeta de datos no válida')
    f=group/r['name']
    part=group/(r['name']+'.part')
    for p in [f,part]:
        validate_path(p)
    return f,part

def remaining(dest,r):
    f,part=paths(dest,r)
    if f.exists():
        return 0
    if r['kind']=='revision':
        return r['size']
    n=part.stat().st_size if part.exists() else 0
    need(n<=r['size'],'Parcial mayor que el original. Aparta '+str(part))
    return r['size']-n

def receipt_write(path,body):
    validate_path(path)
    with tempfile.NamedTemporaryFile('w',encoding='utf8',dir=path.parent,delete=False) as f:
        f.write(body)
    os.replace(f.name,path)

def fetch(dest,r):
    final,part=paths(dest,r)
    final.parent.mkdir(parents=True,exist_ok=True)
    if final.exists():
        sha=measure(final,r)
    else:
        left=remaining(dest,r)
        need(disk(dest)>=left+RESERVE,'Espacio insuficiente')
        if left:
            resume=[] if r['kind']=='revision' else ['--continue-at','-']
            subprocess.run(CURL+['--progress-bar','--max-filesize',str(r['size']),*resume,
                      '--output',str(part),r['url']],check=True)
        sha=measure(part,r)
        need(not final.exists(),'Ha aparecido otro archivo durante la descarga')
        part.rename(final)
    print('  OK',final.name,mb(final.stat().st_size),flush=True)
    receipt={**r,'bytes':final.stat().st_size,'sha256':sha,
             'verified_utc':datetime.datetime.now(datetime.timezone.utc).isoformat()}
    receipt_write(final.with_name(final.name+'.receipt.json'), json.dumps(receipt,indent=2)+'\n')
    receipt_write(final.with_name(final.name+'.sha256'),f'{sha}  {final.name}\n')

def main():
    os.umask(0o077)
    ap=argparse.ArgumentParser(description=__doc__,epilog='Ejemplo: python3 bmind_fetch.py lex gl --get --dest ~/Datasets/bmind')
    ap.add_argument('groups',nargs='+',choices=list(EST),metavar='PERFIL',help=', '.join(EST))
    ap.add_argument('--dest',help='Carpeta dedicada fuera de cualquier repositorio')
    ap.add_argument('--mount',help='Punto de montaje obligatorio del disco externo')
    mode=ap.add_mutually_exclusive_group()
    mode.add_argument('--get',action='store_true',help='Descarga y verifica. Por defecto solo estima, sin red.')
    mode.add_argument('--urls',action='store_true',help='Resuelve fuentes por HTTPS y muestra las URL, sin bajar los datos')
    args=ap.parse_args()
    groups=list(dict.fromkeys(args.groups))
    need(not (args.get or args.mount) or args.dest, 'Indica --dest para descargar o comprobar el disco')
    dest=target(args.dest,args.mount) if args.dest else None
    for g in groups:
        print(f'{g:17} {mb(EST[g]):>14}')
    print('Estimación de datos sin extraer',mb(sum(EST[g] for g in groups)))
    if dest:
        print('Libres',mb(disk(dest)),'en',dest)
    if not (args.get or args.urls):
        print('Plan sin red. Añade --get y --dest CARPETA para descargar.')
        return
    need(shutil.which('curl'),'Falta curl')
    rows=[row for g in groups for row in resolve(g)]
    if args.urls:
        for r in rows:
            print(r['url'],r['kind'],r['check'])
        return
    left=sum(remaining(dest,r) for r in rows)
    print('Pendiente',mb(left),'más reserva de 128 MiB',flush=True)
    need(not left or disk(dest)>=left+RESERVE,'No hay suficiente espacio. Cambia --dest o reduce los perfiles.')
    for r in rows:
        target(dest,args.mount)
        print('Verificando o descargando',r['group'],r['name'],flush=True)
        fetch(dest,r)
    print('Listo. Datos sin extraer. Los recibos y las sumas están junto a cada fichero.')

if __name__=='__main__':
    try:
        main()
    except KeyboardInterrupt:
        sys.exit('Interrumpido. Repite el comando para continuar.')
    except (OSError,ValueError,KeyError,TypeError,subprocess.CalledProcessError) as e:
        sys.exit('Se detuvo la descarga. '+str(e))
