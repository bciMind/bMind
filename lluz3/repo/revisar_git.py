#!/usr/bin/env python3
"""Auditoría de nombres para el estado inicial de bMind. Solo lee Git local."""
from pathlib import Path
import subprocess
import sys
import os

def main():
    if len(sys.argv)!=2:
        sys.exit('Uso: python3 repo/revisar_git.py CARPETA_GIT')
    root=Path(sys.argv[1]).expanduser().resolve(strict=True)
    env={k:v for k,v in os.environ.items() if not k.startswith('GIT_')}
    env.update(GIT_OPTIONAL_LOCKS='0',GIT_NO_LAZY_FETCH='1',GIT_TERMINAL_PROMPT='0')
    def git(*args):
        return subprocess.check_output(['git','-c','core.fsmonitor=false','--no-replace-objects','-C',str(root),*args],env=env)
    if Path(os.fsdecode(git('rev-parse','--show-toplevel').strip())).resolve()!=root:
        sys.exit('Indica la raíz exacta del repositorio.')
    allowed={b'LICENSE.md',b'docs/LICENSE.md',b'README.md',b'.gitignore'}
    issues=[]
    def audit(label,paths):
        extra=sorted(set(paths)-allowed-{b''})
        if extra:
            print(label,'· rutas fuera de la lista',len(extra))
            for path in extra[:6]:
                print(' ',repr(os.fsdecode(path)))
            issues.append(label)
    print('Rama',os.fsdecode(git('rev-parse','--abbrev-ref','HEAD')).strip())
    print('HEAD',git('rev-parse','--short','HEAD').decode().strip())
    if git('rev-parse','--is-shallow-repository').strip()==b'true':
        print('Historial incompleto en el clon superficial.')
        issues.append('shallow')
    audit('índice',git('ls-files','-z').split(b'\0'))
    audit('sin seguimiento, incluidos ignorados',git('ls-files','-z','--others').split(b'\0'))
    for entry in git('ls-files','--stage','-z').split(b'\0'):
        if entry and not entry.startswith(b'100644 '):
            issues.append('modo del índice')
            print('Revisa el modo de',repr(os.fsdecode(entry.split(b'\t',1)[-1])))
    commits=git('rev-list','--all','HEAD').split()
    for c in commits:
        # Incluye rutas borradas en commits posteriores y todas las refs locales.
        entries=git('ls-tree','-rz','--full-tree',c.decode()).split(b'\0')
        paths=[]
        for entry in entries:
            if not entry:
                continue
            info,name=entry.split(b'\t',1)
            paths.append(name)
            if not info.startswith(b'100644 blob '):
                issues.append('modo histórico')
                print('Revisa enlace, ejecutable o submódulo en',c[:10].decode(),repr(os.fsdecode(name)))
        audit('historial '+c[:10].decode(),paths)
    print('Commits locales revisados',len(commits))
    if git('status','--porcelain=v1','--untracked-files=normal'):
        print('Hay cambios locales. Revisa git status y ambos diffs.')
        issues.append('árbol modificado')
    print('Solo nombres, modos y estado. Comprueba contenido, autores, correos y mensajes aparte.')
    if issues:
        sys.exit('Revisión pendiente.')
    print('Sin incidencias en los controles de rutas.')
if __name__=='__main__':
    try:
        main()
    except (OSError,subprocess.CalledProcessError) as e:
        sys.exit('No se pudo completar la comprobación. '+str(e))
