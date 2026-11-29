import json,base64,html,re,unicodedata,os,shutil
from lessons import L
os.chdir(os.path.dirname(os.path.abspath(__file__)))
from ex import E
tpl=open('corretor.py').read()
def md(s): return {"cell_type":"markdown","metadata":{},"source":s}
def cd(s,**m): return {"cell_type":"code","metadata":m,"execution_count":None,"outputs":[],"source":s}
shutil.rmtree('../notebooks',ignore_errors=True);os.mkdir('../notebooks')
for i,(lv,tit,x,ops,c,inp,err,*_) in enumerate(L,1):
    dados={str(k):{"resposta":s,"casos":cs,"exigir":r} for k,(q,s,cs,r) in enumerate(E[i],1)}
    setup=tpl.replace('__DADOS__',base64.b64encode(json.dumps(dados).encode()).decode())
    if i==1:
        x="Python é uma linguagem: você escreve ordens e o computador obedece, linha por linha. No Colab não precisa instalar nada: clique no ▶ da célula (ou Shift+Enter)."
        ops=[("Shift+Enter","roda a célula"),("+ Código","cria uma célula nova"),("indentação","4 espaços marcam o que está dentro de um bloco"),("# nota","comentário, o Python ignora")]
    if "asyncio.run(main())" in c:
        c="# No Colab usamos await main() (em arquivo .py: asyncio.run(main()))\n"+c.replace("asyncio.run(main())","await main()")
    tab="<table>"+"".join(f"<tr><td><code>{html.escape(a)}</code></td><td>{html.escape(b)}</td></tr>" for a,b in ops)+"</table>"
    cells=[md(f"# Lição {i:02}: {tit}\n*Nível {lv}*\n\n{x}"),md("## Todas as opções\n\n"+tab),md("## Exemplo (rode e depois mude os valores)"),cd(c),md(f"⚠️ **Erro comum:** {err}"),
      md("## Exercícios\n1. Rode a célula do corretor (só uma vez).\n2. Escreva seu código **abaixo** da linha `%%corrigir`. Não apague essa linha.\n3. Rode a célula: ✅ funciona ou ❌ com o motivo.\n\nQuando o enunciado disser que uma variável **já existe**, não crie ela de novo."),cd(setup,cellView="form")]
    for k,(q,*_) in enumerate(E[i],1):
        cells+= [md(f"### Exercício {k} {'⭐'*k}\n{q}"),cd(f"%%corrigir {k}\n# escreva seu código aqui\n"),cd(f"# Travou? Tente antes. Depois apague o # e rode:\n# resposta({k})")]
    for z in cells: z["source"]=z["source"].splitlines(True)
    slug=re.sub(r'[^a-z0-9]+','-',unicodedata.normalize('NFKD',tit.lower()).encode('ascii','ignore').decode()).strip('-')
    json.dump({"nbformat":4,"nbformat_minor":0,"metadata":{"colab":{"name":f"{i:02}-{slug}.ipynb"},"kernelspec":{"name":"python3","display_name":"Python 3"}},"cells":cells},open(f'../notebooks/{i:02}-{slug}.ipynb','w'),ensure_ascii=False,indent=1)
print(len(os.listdir('../notebooks')))
