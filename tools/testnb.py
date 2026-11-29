import json,glob,builtins
from IPython.core.interactiveshell import InteractiveShell
from ex import E
sh=InteractiveShell.instance();bad=[]
for i,f in enumerate(sorted(glob.glob('../notebooks/*.ipynb')),1):
    cells=json.load(open(f))["cells"]
    setup=[''.join(c["source"]) for c in cells if c["metadata"].get("cellView")][0]
    sh.reset();sh.run_cell(setup,silent=True).raise_error()
    ev=sh.user_ns["_avaliar"]
    for k,(q,s,cs,r) in enumerate(E[i],1):
        ok,msg=ev(str(k),s)
        if not ok: bad.append((i,k,msg))
        for wrong in ("# nada","pass","print('x')"):
            if ev(str(k),wrong)[0]: bad.append((i,k,"aceitou errado "+wrong))
    sh.run_cell("%%corrigir 1\n"+E[i][0][1]).raise_error()
    assert sh.user_ns["_OK"]=={"1"},(i,"magic")
for code,n in (("while True: pass","1"),("x=(","1")): print(ev(n,code)[1][:90])
print("problemas:",bad)
