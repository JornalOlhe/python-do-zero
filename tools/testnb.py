"""Testa as 84 respostas dentro de um kernel real, usando o corretor local."""
import glob,os,nbformat
from nbclient import NotebookClient
from ex import E
os.chdir(os.path.dirname(os.path.abspath(__file__)))
local=os.path.abspath('../corretor.py')
ok=0;bad=[]
for i,f in enumerate(sorted(glob.glob('../notebooks/*.ipynb')),1):
    nb=nbformat.read(f,4);nbformat.validate(nb);k=0
    nb.cells[1].source=f"exec(open({local!r},encoding='utf-8').read()); iniciar({i})"
    for c in list(nb.cells):
        if c.source.startswith('%%corrigir'):
            c.source=f"%%corrigir {k+1}\n"+E[i][k][1];k+=1
    for w in ("# nada","print('x')"):
        for n in (1,2,3): nb.cells.append(nbformat.v4.new_code_cell(f"assert not _avaliar('{n}', {w!r})[0]"))
    NotebookClient(nb,timeout=60,allow_errors=True).execute()
    for c in nb.cells:
        for o in c.get('outputs',[]):
            if o.output_type=='error': bad.append((i,o.ename,o.evalue[:80]))
            ok+=o.get('text','').count('✅')
print("aprovados",ok,"de 84; erros",bad)
