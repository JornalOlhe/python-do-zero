import glob,re,html,io,tokenize,keyword,builtins
from lessons import L
import os,unicodedata
os.chdir(os.path.dirname(os.path.abspath(__file__)))
css=open('estilo.css').read()
REPO='JornalOlhe/python-do-zero'
def slug(t): return re.sub(r'[^a-z0-9]+','-',unicodedata.normalize('NFKD',t.lower()).encode('ascii','ignore').decode()).strip('-')
css=css.replace('--signal:oklch(.63 .19 42)','--signal:oklch(.55 .19 255)').replace(' 70)',' 255)').replace('var(--font-sans)','var(--font-sans)')
css=css.replace('--font-sans:"Archivo"','--font-sans:"DM Sans"').replace('--font-display:"Manrope"','--font-display:"Space Grotesk"')
css+='''
.brand b{margin-right:0}.hero h1 .m{padding-bottom:.18em;margin-bottom:-.1em}
.hero{background:radial-gradient(circle at 80% 25%,oklch(.42 .14 255),var(--night) 62%)}
.lay-g{display:grid;gap:2rem;margin-top:3rem}.lay-g>*{min-width:0}
.toc{border:1px solid var(--border);background:var(--card);padding:1rem}.toc summary{cursor:pointer}
.toc ol{margin-top:.75rem}.toc a{display:flex;gap:.6rem;padding:.35rem 0;font-size:.85rem}.toc a:hover{color:var(--signal)}.toc a i{font-style:normal;color:var(--signal);width:1.6rem;flex:none}.toc a.done::after{content:"✓";color:var(--signal);margin-left:auto}
.meter{height:3px;background:var(--muted);margin:.75rem 0}.meter div{height:100%;width:0;background:var(--signal);transition:width .4s}
.les{border-top:1px solid var(--border);padding:3rem 0;scroll-margin-top:5rem}.les h3{font-size:1.9rem;line-height:1.15;margin:.75rem 0}.les>p{max-width:46rem;line-height:1.7}
.les h4{margin:1.75rem 0 .6rem}
table{width:100%;border-collapse:collapse;font-size:.875rem}td{border-bottom:1px solid var(--border);padding:.6rem .75rem .6rem 0;vertical-align:top;overflow-wrap:anywhere}td:first-child{width:42%}code,pre{font-family:"JetBrains Mono",ui-monospace,monospace}td code{color:var(--signal);font-size:.8rem}
.code{position:relative;background:var(--night);color:var(--paper)}pre{margin:0;padding:3rem 1.25rem 1.25rem;overflow-x:auto;font-size:.8rem;line-height:1.65;tab-size:4}
.cp{position:absolute;top:.5rem;right:.5rem;border:1px solid var(--signal);color:var(--paper);padding:.3rem .7rem;font-size:.7rem}.cp:hover{background:var(--signal)}
.k{color:oklch(.75 .14 255)}.s{color:oklch(.82 .13 140)}.c{color:oklch(.65 .02 255)}.n{color:oklch(.82 .13 75)}.b{color:oklch(.82 .1 200)}
.warn{border-left:3px solid var(--signal);background:color-mix(in oklab,var(--signal) 9%,transparent);padding:.9rem 1rem;margin-top:1.25rem;font-size:.9rem}
.ex summary{cursor:pointer;color:var(--signal);font-weight:600;margin:.5rem 0}
.done-l{display:flex;gap:.75rem;align-items:center;margin-top:1.5rem;cursor:pointer;font-weight:600}.done-l input{width:1.25rem;height:1.25rem;accent-color:var(--signal)}
@media(min-width:1024px){.lay-g{grid-template-columns:17rem 1fr;gap:4rem}.toc{position:sticky;top:6rem;align-self:start;max-height:calc(100vh - 8rem);overflow:auto}}
'''
e=html.escape
BI=set(dir(builtins))
def hl(src):
    lines=src.splitlines(True); off=[0]
    for l in lines: off.append(off[-1]+len(l))
    out=[];last=0
    for t in tokenize.generate_tokens(io.StringIO(src).readline):
        cls=None; n=tokenize.tok_name[t.type]
        if n=='COMMENT':cls='c'
        elif n=='STRING' or n.startswith('FSTRING'):cls='s'
        elif n=='NUMBER':cls='n'
        elif n=='NAME':cls='k' if keyword.iskeyword(t.string) else 'b' if t.string in BI else None
        if not cls: continue
        a=off[t.start[0]-1]+t.start[1]; b=off[t.end[0]-1]+t.end[1]
        if a<last or b<=a: continue
        # f-string com chaves duplicadas: usa o texto original
        out.append(e(src[last:a])+f'<span class="{cls}">{e(src[a:b])}</span>');last=b
    return ''.join(out)+e(src[last:])
code=lambda c:f'<div class="code"><button class="cp" type="button">Copiar</button><pre><code>{hl(c)}</code></pre></div>'
toc='';body=''
for i,(lv,t,x,ops,c,inp,err,ex,sol) in enumerate(L,1):
    toc+=f'<li><a href="#l{i}"><i>{i:02}</i>{e(t)}</a></li>'
    rows=''.join(f'<tr><td><code>{e(a)}</code></td><td>{e(b)}</td></tr>' for a,b in ops)
    body+=f'''<article class="les" id="l{i}"><p class="label sig">Lição {i:02} · {lv}</p><h3>{e(t)}</h3><p>{e(x)}</p>
<h4 class="label mut">Todas as opções</h4><table>{rows}</table><h4 class="label mut">Exemplo</h4>{code(c)}
<p class="warn"><b>Erro comum:</b> {e(err)}</p><h4 class="label mut">Sua vez</h4><p>{e(ex)}</p><details class="ex"><summary>Ver resposta</summary>{code(sol)}</details>
<p><a class="btn" style="margin-top:1.5rem" target="_blank" rel="noopener" href="https://colab.research.google.com/github/{REPO}/blob/main/notebooks/{i:02}-{slug(t)}.ipynb">Fazer exercícios no Colab ↗</a></p>
<label class="done-l"><input type="checkbox" data-l="{i}">Concluí e refiz sem olhar</label></article>'''
N=len(L)
head=lambda n,k,t:f'<div class="reveal reveal-split heading"><span class="rule"></span><p class="label sig">{n} / {k}</p><h2>{t}</h2></div>'
nav=[("Comece","sobre"),("Lições","licoes"),("Como estudar","metodo"),("Revisão","revisao")]
links=''.join(f'<a class="l label" href="#{h}"><span>0{i}</span>{n}</a>' for i,(n,h) in enumerate(nav,1))
mlinks=''.join(f'<a class="l" href="#{h}">{n}<span class="label sig">0{i}</span></a>' for i,(n,h) in enumerate(nav,1))
brand='<a href="#inicio" class="brand"><b>P</b>YTHON <small>do zero</small></a>'
steps=[("Ler","Leia a explicação e a tabela de opções uma vez, sem decorar."),("Digitar","Digite o exemplo você mesmo. Não cole. Rode e compare."),("Mudar","Troque valores, quebre o código de propósito e leia o erro."),("Repetir","Refaça o exercício sem olhar no dia seguinte, depois de 3 e de 7 dias.")]
st=''.join(f'<li class="method-step"><span class="method-dot"></span><p class="label sig">0{i}</p><h3>{a}</h3><p class="d">{b}</p></li>' for i,(a,b) in enumerate(steps,1))
rev=[("Lições 1–6","Leia dois números e mostre soma, divisão inteira e resto em uma f-string."),("Lições 7–10","Mostre de 1 a 100: Fizz (múltiplo de 3), Buzz (de 5), FizzBuzz (dos dois)."),("Lições 11–15","Dado um texto, conte as palavras e mostre as 3 mais usadas."),("Lições 16–21","Salve contatos em JSON, tratando arquivo inexistente e entrada errada."),("Lições 22–28","Transforme a agenda em classes, com testes e banco SQLite.")]
rv=''.join(f'<div class="reveal it"><span class="label sig">0{i}</span><div><h3>{a}</h3><p>{b}</p></div></div>' for i,(a,b) in enumerate(rev,1))
lead="Vá na ordem. Cada lição usa a anterior: primeiro valores, depois condições, repetições, coleções, funções e só então projetos grandes."
page=f'''<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Python do zero — guia completo</title>
<script>document.documentElement.classList.add('js')</script>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Space+Grotesk:wght@400;500;600;700&family=JetBrains+Mono&display=swap">
<style>{css}</style></head><body><main>
<header class="hdr" id="hdr"><div class="shell bar">{brand}<nav class="nav">{links}<a class="cta" href="#l1">Começar</a></nav><button class="burger" id="burger" type="button" aria-label="Abrir menu" aria-expanded="false">☰</button></div><div class="prog"><div id="bar"></div></div><nav class="mnav" id="mnav">{mlinks}<a class="cta" href="#l1">Começar</a></nav></header>
<section class="hero hero-pin" id="inicio"><div class="full grid-bg" style="opacity:.25"></div><div class="full hero-shade" style="background:var(--night)"></div><div class="hero-copy shell">
<div style="max-width:64rem"><p class="label eyebrow hero-in"><i class="ch-line"></i>Guia completo em ordem</p><h1><span class="m"><span class="ch-rise">Python,</span></span><span class="m"><span class="ch-rise" style="animation-delay:.15s;opacity:.78">do zero.</span></span></h1></div>
<div class="foot hero-in" style="--d:500"><p>Do primeiro print até classes, banco de dados e projeto final, com todas as opções de cada assunto.</p><div class="stats"><div><strong>{N}</strong><span>lições</span></div><div><strong>3</strong><span>níveis</span></div></div><a class="lnk" href="#licoes">Ir para as lições ↓</a></div></div></section>
<div class="over"><section class="sec grid-bg" id="sobre"><div class="shell">{head("01","Comece aqui","Aprender de novo é mais rápido.")}<div class="about-g"><p class="lead scrub" id="scrub">{' '.join(f'<span style="--i:{i}">{w}</span>' for i,w in enumerate(lead.split()))}</p><p class="txt reveal">Estude uma ou duas lições por dia. Marque as concluídas: o progresso fica salvo neste navegador.</p></div></div></section>
<section class="sec" id="licoes"><div class="shell">{head("02","Lições","Um passo de cada vez.")}<div class="lay-g"><details class="toc" id="toc"><summary class="label">Índice · <span id="count">0</span>/{N}</summary><div class="meter"><div id="meter"></div></div><ol>{toc}</ol></details><div>{body}</div></div></div></section>
<section class="sec" id="metodo"><div class="shell">{head("03","Como estudar","Repetição que fixa.")}<div class="method-g"><div class="method-list" style="grid-column:1/-1;position:relative"><span class="method-rail"></span><ol>{st}</ol></div></div></div></section>
<section class="pill-sec" id="revisao"><div class="shell"><div class="reveal l"><p class="label sig">Revisão</p><h2>Prove que aprendeu.</h2><p class="lt">Faça cada desafio sem consultar. Travou? Volte à lição indicada.</p></div><div class="r">{rv}</div></div></section>
<footer><div class="shell"><div class="bot"><p>Guia Python do zero</p><a href="#inicio">Voltar ao início ↑</a></div></div><p class="footer-mark" id="mark">PYTHON</p></footer></div></main>
<script>
const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)],clamp=n=>Math.min(1,Math.max(0,n));
const io=new IntersectionObserver(es=>es.forEach(e=>{{if(e.isIntersecting){{e.target.classList.add('is-visible');io.unobserve(e.target)}}}}),{{threshold:.05}});$$('.reveal').forEach(e=>io.observe(e));
const hdr=$('#hdr'),sc=$('#scrub'),hero=$('#inicio');sc.style.setProperty('--n',sc.children.length);
function tick(){{const y=scrollY,m=document.documentElement.scrollHeight-innerHeight;hdr.classList.toggle('on',y>40);hdr.classList.toggle('sm',y>40);$('#bar').style.transform=`scaleX(${{clamp(y/m)}})`;const p=clamp(y/hero.offsetHeight);hero.style.setProperty('--hero-p',p);hero.toggleAttribute('data-away',p===1);sc.style.setProperty('--p',clamp((innerHeight*.9-sc.getBoundingClientRect().top)/(innerHeight*.5)))}}
addEventListener('scroll',()=>requestAnimationFrame(tick),{{passive:true}});tick();
const mn=$('#mnav'),bg=$('#burger'),menu=o=>{{mn.classList.toggle('open',o);bg.setAttribute('aria-expanded',o);bg.textContent=o?'✕':'☰';hdr.classList.toggle('on',o||scrollY>40)}};bg.onclick=()=>menu(!mn.classList.contains('open'));$$('#mnav a').forEach(a=>a.onclick=()=>menu(false));
if(innerWidth>=1024)$('#toc').open=true;
let done=[];try{{done=JSON.parse(localStorage.getItem('py-guia'))||[]}}catch{{}}
const boxes=$$('[data-l]'),paint=()=>{{const d=boxes.filter(b=>b.checked);$('#count').textContent=d.length;$('#meter').style.width=d.length/boxes.length*100+'%';boxes.forEach(b=>$(`.toc a[href="#l${{b.dataset.l}}"]`).classList.toggle('done',b.checked))}};
boxes.forEach(b=>{{b.checked=done.includes(b.dataset.l);b.onchange=()=>{{paint();try{{localStorage.setItem('py-guia',JSON.stringify(boxes.filter(x=>x.checked).map(x=>x.dataset.l)))}}catch{{}}}}}});paint();
$$('.cp').forEach(b=>b.onclick=async()=>{{try{{await navigator.clipboard.writeText(b.nextElementSibling.textContent);b.textContent='Copiado'}}catch{{const r=document.createRange();r.selectNodeContents(b.nextElementSibling);getSelection().removeAllRanges();getSelection().addRange(r);b.textContent='Selecionado'}}setTimeout(()=>b.textContent='Copiar',1500)}});
</script></body></html>'''
open('../index.html','w').write(page); print(N,len(page))
