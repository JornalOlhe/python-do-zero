"""Gera os cadernos (../notebooks) e o corretor (../corretor.py)."""
import json,base64,re,unicodedata,os,shutil
from lessons import L
from ex import E
from dicas import D
os.chdir(os.path.dirname(os.path.abspath(__file__)))
URL='https://raw.githubusercontent.com/JornalOlhe/python-do-zero/main/corretor.py'
def md(s): return {"cell_type":"markdown","metadata":{},"source":s.splitlines(True)}
def cd(s,**m): return {"cell_type":"code","metadata":m,"execution_count":None,"outputs":[],"source":s.splitlines(True)}
dados={i:{k:{"resposta":s,"casos":cs,"exigir":r} for k,(q,s,cs,r) in enumerate(E[i],1)} for i in E}
open('../corretor.py','w',encoding='utf-8').write(open('corretor.py',encoding='utf-8').read().replace('__DADOS__',base64.b64encode(json.dumps(dados).encode()).decode()))
shutil.rmtree('../notebooks',ignore_errors=True);os.mkdir('../notebooks')
for i,l in enumerate(L,1):
    tit=l[1]
    cells=[md(f"# Lição {i:02}: {tit}"),
      cd(f'#@title ▶️ Rode primeiro {{ display-mode: "form" }}\nfrom urllib.request import urlopen\nexec(urlopen("{URL}").read()); iniciar({i})',cellView="form")]
    for k,(q,*_) in enumerate(E[i],1):
        q=q.replace('*','\\*'); dica=D[i][k-1].replace('`',"'")
        cells+=[md(f"**{k}.** {q}\n\n💡 `{dica}`"),cd(f"%%corrigir {k}\n# seu código aqui\n")]
    slug=re.sub(r'[^a-z0-9]+','-',unicodedata.normalize('NFKD',tit.lower()).encode('ascii','ignore').decode()).strip('-')
    json.dump({"nbformat":4,"nbformat_minor":0,"metadata":{"colab":{"name":f"{i:02}-{slug}.ipynb"},"kernelspec":{"name":"python3","display_name":"Python 3"}},"cells":cells},open(f'../notebooks/{i:02}-{slug}.ipynb','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print(len(os.listdir('../notebooks')))
