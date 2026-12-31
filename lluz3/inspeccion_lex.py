#!/usr/bin/env python3
"""Inspección opcional del perfil lex sin extraerlo. No requiere NLTK."""
from pathlib import Path
import sys
import zipfile
import unicodedata as ud
from collections import defaultdict

def key(s):
    return ud.normalize("NFC",s).strip().lower().replace("_"," ")

def main():
    if len(sys.argv)<2:
        raise SystemExit("Uso: python3 inspeccion_lex.py CARPETA_DATOS [lema ...]")
    root=Path(sys.argv[1]).expanduser()/"lex"
    words = sys.argv[2:] or ['abstracción','abstração','abstraction','marco','marquo']
    query = {key(w) for w in words}
    rows=defaultdict(lambda:defaultdict(set))
    # La edición de OMW empaquetada por NLTK puede colocar los ficheros
    # de Galician y Spanish bajo mcr/ y el portugués bajo por/.
    langs=('glg','por','spa','eng')
    with zipfile.ZipFile(root/'omw-1.4.zip') as archive:
        for lang in langs[:-1]:
            paths=[s for s in archive.namelist() if s.endswith('/wn-data-'+lang+'.tab')]
            if len(paths)!=1:
                raise SystemExit('No encuentro la tabla esperada para '+lang+' en '+str(root))
            with archive.open(paths[0]) as src:
                for raw in src:
                    fields=raw.decode('utf-8').rstrip('\r\n').split('\t')
                    if len(fields)==3 and fields[1]==lang+':lemma':
                        rows[fields[0]][lang].add(fields[2])
    with zipfile.ZipFile(root/'wordnet.zip') as archive:
        for pos,label in [('n','noun'),('v','verb'),('a','adj'),('r','adv')]:
            with archive.open('wordnet/data.'+label) as src:
                for raw in src:
                    if not raw[:1].isdigit():
                        continue
                    fields=raw.decode('utf-8').partition('|')[0].split()
                    for i in range(4,4+2*int(fields[3],16),2):
                        lemma=fields[i].replace('_',' ')
                        rows[fields[0]+'-'+pos]['eng'].add(lemma)
    print('PWN3\t'+'\t'.join(langs))
    seen=set()
    for concept,entries in sorted(rows.items()):
        matched={key(s) for values in entries.values() for s in values} & query
        if matched:
            seen.update(matched)
            print(concept+'\t'+'\t'.join(', '.join(sorted(entries.get(l,()))) or '—' for l in langs))
    for w in sorted(query-seen):
        print('Sin coincidencia literal en estas tablas:',w,file=sys.stderr)

if __name__=="__main__":
    try:
        main()
    except (OSError,ValueError,KeyError,zipfile.BadZipFile) as e:
        sys.exit('Comprueba los dos ZIP del perfil lex. '+str(e))
