"""Gera os cadernos (../notebooks) e o corretor (../corretor.py)."""
import ast,json,base64,re,unicodedata,os,shutil,textwrap
from lessons import L
from ex import E
os.chdir(os.path.dirname(os.path.abspath(__file__)))
URL='https://raw.githubusercontent.com/JornalOlhe/python-do-zero/main/corretor.py'
def mostrar(preparo):
    """Linhas que aparecem prontas na célula (valores do primeiro teste)."""
    linhas=[]
    for s in ast.parse(preparo).body:
        t=getattr(s,'targets',[None])[0]
        if isinstance(t,ast.Tuple) and isinstance(s.value,ast.Tuple):
            linhas+=[f"{ast.unparse(a)} = {ast.unparse(v)}" for a,v in zip(t.elts,s.value.elts)]
        else: linhas.append(ast.unparse(s))
    return "".join(l+"\n" for l in linhas)
def cd(s,**m): return {"cell_type":"code","metadata":m,"execution_count":None,"outputs":[],"source":s.splitlines(True)}
dados={i:{k:{"resposta":s,"casos":cs,"exigir":r} for k,(q,s,cs,r) in enumerate(E[i],1)} for i in E}
open('../corretor.py','w',encoding='utf-8').write(open('corretor.py',encoding='utf-8').read().replace('__DADOS__',base64.b64encode(json.dumps(dados).encode()).decode()))
shutil.rmtree('../notebooks',ignore_errors=True);os.mkdir('../notebooks')
for i,l in enumerate(L,1):
    tit=l[1]
    cells=[cd(f'#@title ▶️ Lição {i:02}: {tit} (aperte para começar) {{ display-mode: "form" }}\nfrom urllib.request import urlopen\nexec(urlopen("{URL}").read()); iniciar({i})',cellView="form")]
    for k,(q,_,casos,_r) in enumerate(E[i],1):
        pergunta=textwrap.fill(q,75,initial_indent=f"# {k}) ",subsequent_indent="#    ",break_long_words=False)
        cells.append(cd(pergunta+"\n"+mostrar(casos[0][0])))
    slug=re.sub(r'[^a-z0-9]+','-',unicodedata.normalize('NFKD',tit.lower()).encode('ascii','ignore').decode()).strip('-')
    json.dump({"nbformat":4,"nbformat_minor":0,"metadata":{"colab":{"name":f"{i:02}-{slug}.ipynb"},"kernelspec":{"name":"python3","display_name":"Python 3"}},"cells":cells},open(f'../notebooks/{i:02}-{slug}.ipynb','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print(len(os.listdir('../notebooks')))
