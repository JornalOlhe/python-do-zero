# (nivel, titulo, explicacao, [(opcao, o que faz)], codigo, entrada, erro_comum, exercicio, solucao)
L = []
def add(*a): L.append(a)
B,I,A="Básico","Intermediário","Avançado"

add(B,"Instalar e rodar","Python é uma linguagem: você escreve ordens e o computador obedece, linha por linha, de cima para baixo. Baixe em python.org (no Windows, marque 'Add python.exe to PATH') e use o VS Code ou o IDLE.",
[("python --version","mostra a versão (no Mac/Linux: python3)"),("python","abre o modo interativo; saia com exit()"),("python arquivo.py","roda um arquivo"),("IDLE / VS Code","editores para escrever o código"),("indentação","4 espaços marcam o que está dentro de um bloco")],
'''print("Olá, mundo!")
print("Estou aprendendo Python de novo")''',"",
"Escrever Print com P maiúsculo. Python diferencia maiúsculas de minúsculas.",
"Mostre seu nome e sua cidade em duas linhas.",'''print("Henrique")
print("Brasil")''')

add(B,"print, comentários e input","print mostra, input pergunta, e # cria um comentário que o Python ignora. O input sempre devolve texto.",
[('print(a, b)',"mostra vários valores separados por espaço"),('sep="-"',"troca o separador"),('end=""',"troca o fim da linha"),('\\n  \\t  \\\\  \\"',"nova linha, tabulação, barra, aspas"),('""" texto """',"texto com várias linhas"),('input("pergunta")',"lê o que a pessoa digita"),('# nota',"comentário")],
'''# pergunta o nome
nome = input("Seu nome: ")
print("Oi", nome, sep=", ", end="!\\n")
print("linha 1\\nlinha 2")''',"Ana\n",
"Somar o resultado de input sem converter: '2' + '3' vira '23'.",
"Pergunte a comida favorita e responda com uma frase.",'''comida = input("Comida favorita: ")
print("Eu também gosto de", comida)''')

add(B,"Variáveis e tipos","Variável é um nome para um valor. O tipo diz o que o valor é.",
[("int","número inteiro: 10"),("float","com ponto: 2.5"),("str",'texto: "oi"'),("bool","True ou False"),("None","nada, vazio"),("complex","número complexo: 2+3j"),("type(x) / isinstance(x, int)","descobre ou confere o tipo"),("a, b = 1, 2","cria várias de uma vez; a, b = b, a troca"),("PI = 3.14","maiúsculas indicam constante (só convenção)"),("regras de nome","letras, números e _; não começa com número nem usa palavra reservada")],
'''idade = 20
altura = 1.75
ativo = True
nada = None
a, b = 1, 2
a, b = b, a
print(type(idade), type(altura))
print(a, b, isinstance(ativo, bool), nada)''',"",
"Usar uma variável antes de criar: NameError.",
"Crie x=5 e y=9 e troque os valores.",'''x, y = 5, 9
x, y = y, x
print(x, y)''')

add(B,"Conversão e números","Converta tipos para fazer contas com o que veio do input.",
[("int() float() str() bool()","convertem valores"),("0, 0.0, '', [], None","viram False; o resto vira True"),("abs(x)","valor sem sinal"),("round(x, 2)","arredonda"),("divmod(a, b)","quociente e resto juntos"),("pow(a, b)","potência"),("min() max() sum()","menor, maior, soma"),("import math","sqrt, ceil, floor, pi, factorial, gcd"),("1_000_000","_ facilita ler"),("0b101 0o7 0xFF","binário, octal, hexadecimal; bin() oct() hex()"),("Decimal / Fraction","contas exatas")],
'''import math
from decimal import Decimal
n = int(input("Número: "))
print(n * 2, float(n), str(n) + "!")
print(math.sqrt(n), math.ceil(2.1), math.floor(2.9))
print(divmod(17, 5), round(3.14159, 2))
print(0.1 + 0.2, Decimal("0.1") + Decimal("0.2"))''',"16\n",
"int('2.5') dá erro. Use float('2.5') primeiro.",
"Leia um preço e mostre com 10% de desconto.",'''preco = float(input("Preço: "))
print(round(preco * 0.9, 2))''')

add(B,"Todos os operadores","Operadores fazem contas, comparam e combinam valores.",
[("+ - * /","soma, subtrai, multiplica, divide (/ sempre dá float)"),("//  %  **","divisão inteira, resto, potência"),("= += -= *= /= //= %= **=","atribuir e atualizar"),("&= |= ^= >>= <<=","atribuição bit a bit"),("== != > < >= <=","comparar (dá True ou False)"),("1 < x < 10","comparação encadeada"),("and  or  not","lógicos"),("is / is not","é o mesmo objeto? use com None"),("in / not in","está dentro?"),("& | ^ ~ << >>","operam nos bits"),(":=","atribui dentro de uma expressão (walrus)"),("ordem","() , ** , sinal , * / // % , + - , << >> , & , ^ , | , comparações , not , and , or")],
'''a, b = 17, 5
print(a + b, a - b, a * b, a / b)
print(a // b, a % b, 2 ** 3)
a += 3
print(a, 1 < b < 10)
print(a > 0 and b > 0, not a == b)
print("py" in "python", None is None)
print(6 & 3, 6 | 3, 6 ^ 3, ~6, 1 << 3, 16 >> 2)
print(2 + 3 * 4, (2 + 3) * 4)''',"",
"Confundir = (guardar) com == (comparar).",
"Descubra se um número é par.",'''n = 8
print(n % 2 == 0)''')

add(B,"Textos (str)","Texto é uma sequência de letras. A contagem começa em 0 e o texto não muda: os métodos criam um novo.",
[("t[0] t[-1]","primeira e última letra"),("t[a:b:passo]","fatia; t[::-1] inverte"),("len(t)","tamanho"),("upper lower title capitalize swapcase casefold","mudam maiúsculas"),("strip lstrip rstrip removeprefix removesuffix","limpam as pontas"),("split splitlines join partition","separam e juntam"),("replace find index count","trocam e procuram"),("startswith endswith","testam o começo e o fim"),("isdigit isalpha isalnum isspace isupper islower","testam o conteúdo"),("center ljust rjust zfill","alinham e completam"),('f"{x:.2f}"',"f-string; {x:>8} alinha, {x:,} milhar, {x:.0%} porcento, {x=} mostra nome")],
'''t = "  Python é legal  "
s = t.strip()
print(s.upper(), len(s))
print(s[0], s[-1], s[0:6], s[::-1])
print(s.split(), "-".join(["a", "b"]))
print(s.replace("legal", "top"), s.count("a"), s.find("é"))
v = 1234.5
print(f"R$ {v:,.2f} | {0.25:.0%} | {7:03} | {v=}")''',"",
"Tentar t[0] = 'x'. Texto é imutável: crie outro.",
"Veja se 'arara' é palíndromo.",'''p = "arara"
print(p == p[::-1])''')

add(B,"Condição: if, elif, else","O programa escolhe um caminho. O bloco de dentro é recuado 4 espaços e a linha de cima termina com dois pontos.",
[("if","se for verdade"),("elif","senão, se (pode ter vários)"),("else","em qualquer outro caso"),("if aninhado","um if dentro de outro"),("a if cond else b","if em uma linha"),("and / or / not","juntam condições"),("if lista:","vazio conta como False"),("x or 'padrão'","usa o padrão se x for vazio"),("pass","bloco que ainda não faz nada")],
'''nota = float(input("Nota: "))
if nota >= 7:
    print("Aprovado")
elif nota >= 5:
    print("Recuperação")
else:
    print("Reprovado")
status = "ok" if nota >= 5 else "estudar"
nome = "" or "Visitante"
print(status, nome)''',"6\n",
"Esquecer os dois pontos ou misturar recuos: SyntaxError / IndentationError.",
"Diga se um número é positivo, negativo ou zero.",'''n = -3
if n > 0:
    print("positivo")
elif n < 0:
    print("negativo")
else:
    print("zero")''')

add(B,"Condição: match / case","Compara um valor com vários formatos. Existe a partir do Python 3.10.",
[("case 1:","valor exato"),("case 'a' | 'b':","um ou outro"),("case [x, y]:","lista com dois itens"),("case [x, *resto]:","primeiro e o resto"),("case {'tipo': t}:","dicionário com a chave"),("case int(n) if n > 0:","tipo com condição extra"),("case _:","qualquer outra coisa")],
'''def ver(x):
    match x:
        case 0:
            return "zero"
        case "s" | "sim":
            return "confirmado"
        case [a, b]:
            return f"par {a},{b}"
        case [a, *resto]:
            return f"começa com {a}"
        case {"tipo": t}:
            return f"tipo {t}"
        case int(n) if n > 0:
            return "positivo"
        case _:
            return "não sei"

for item in [0, "sim", [1, 2], [1, 2, 3], {"tipo": "A"}, 5, -1]:
    print(ver(item))''',"",
"Colocar case _ antes dos outros: ele pega tudo.",
"Com match, traduza 1, 2, 3 em um, dois, três.",'''n = 2
match n:
    case 1: print("um")
    case 2: print("dois")
    case 3: print("três")''')

add(B,"Repetição: while","Repete enquanto a condição for verdadeira. Algo dentro precisa fazê-la ficar falsa.",
[("while cond:","repete enquanto for verdade"),("while True:","repete até um break"),("break","sai do laço"),("continue","pula para a próxima volta"),("else","roda se o laço terminar sem break"),("contador / acumulador","i += 1 e total += x"),("while (x := ...) :","lê e testa na mesma linha")],
'''i = 0
while i < 5:
    i += 1
    if i == 2:
        continue
    print(i)
else:
    print("fim sem break")

total = 0
while (txt := input("Número (vazio sai): ")) != "":
    total += int(txt)
print("Total:", total)

while True:
    break''',"4\n6\n\n",
"Esquecer o i += 1: laço infinito (pare com Ctrl+C).",
"Faça uma contagem regressiva de 5 até 1.",'''n = 5
while n > 0:
    print(n)
    n -= 1''')

add(B,"Repetição: for e range","Percorre cada item de uma sequência. Use for quando souber o que percorrer e while quando depender de uma condição.",
[("for x in coisa:","lista, texto, dicionário, arquivo..."),("range(fim)","de 0 até fim-1"),("range(ini, fim, passo)","passo negativo conta para trás"),("enumerate(l, start=1)","posição e valor"),("zip(a, b, strict=True)","anda em duas listas juntas"),("reversed() sorted()","ao contrário e em ordem"),("break continue else","iguais ao while"),("for aninhado","laço dentro de laço"),("_","quando o valor não importa")],
'''for i in range(1, 6):
    print(i, end=" ")
print()
for i in range(10, 0, -3):
    print(i, end=" ")
print()
nomes, notas = ["Ana", "Bia"], [8, 9]
for pos, nome in enumerate(nomes, start=1):
    print(pos, nome)
for nome, nota in zip(nomes, notas):
    print(nome, nota)
for linha in range(1, 4):
    print("*" * linha)
for n in range(2, 10):
    if n == 7:
        print("achei")
        break
else:
    print("não achei")''',"",
"Achar que range(1, 5) inclui o 5. Ele para no 4.",
"Mostre a tabuada do 7.",'''for i in range(1, 11):
    print(f"7 x {i} = {7*i}")''')

add(B,"Listas","Coleção em ordem que pode mudar.",
[("append extend insert","adicionam"),("remove pop del clear","removem"),("index count","procuram e contam"),("sort(key=, reverse=) reverse","ordenam a própria lista"),("sorted(l)","cria cópia ordenada"),("copy() l[:]","copiam (b = a NÃO copia)"),("copy.deepcopy","copia listas dentro de listas"),("l[1:3] = [...]","troca um pedaço"),("a + b, l * 3, x in l","juntar, repetir, conferir"),("a, *b = l","desempacota")],
'''l = [3, 1, 2]
l.append(5); l.extend([4, 4]); l.insert(0, 9)
print(l)
l.remove(9); ultimo = l.pop(); del l[0]
print(l, ultimo, l.index(5), l.count(4))
l.sort(reverse=True)
print(l, sorted(l), l[1:3])
copia = l.copy(); copia.clear()
primeiro, *resto = l
matriz = [[1, 2], [3, 4]]
print(primeiro, resto, matriz[1][0], len(l), sum(l), max(l))''',"",
"x = l.sort() deixa x como None.",
"Some só os números pares de uma lista.",'''l = [1, 2, 3, 4]
total = 0
for n in l:
    if n % 2 == 0:
        total += n
print(total)''')

add(B,"Tuplas","Como lista, mas não muda. Ótima para dados fixos.",
[("(1, 2)","cria"),("(1,)","um item precisa da vírgula"),("count index","únicos métodos"),("x, y = ponto","desempacota"),("chave de dicionário","tupla pode, lista não"),("namedtuple","tupla com nomes")],
'''from collections import namedtuple
p = (10, 20)
x, y = p
Ponto = namedtuple("Ponto", "x y")
q = Ponto(1, 2)
print(x, y, p.count(10), p.index(20), (5,), q.x)''',"",
"(5) é só o número 5.",
"Desempacote ('Ana', 17, 'SP').",'''nome, num, uf = ("Ana", 17, "SP")
print(nome, num, uf)''')

add(B,"Conjuntos (set)","Coleção sem itens repetidos e sem ordem garantida.",
[("{1, 2} / set()","cria ({} é dicionário vazio)"),("add update","adicionam"),("remove discard pop clear","removem (discard não dá erro)"),("a | b","união"),("a & b","o que há nos dois"),("a - b","só em a"),("a ^ b","só em um deles"),("<= >= isdisjoint","subconjunto, superconjunto, nada em comum"),("frozenset","conjunto que não muda")],
'''a, b = {1, 2, 3}, {3, 4}
a.add(9); a.discard(100); a.remove(9)
print(a | b, a & b, a - b, a ^ b)
print({1} <= a, a.isdisjoint({8}), frozenset(a))
print(set([1, 1, 2, 2]))''',"",
"Tentar a[0]: conjunto não tem posição.",
"Remova repetidos de uma lista.",'''l = [1, 2, 2, 3, 3]
print(list(set(l)))''')

add(B,"Dicionários","Guarda pares chave: valor, como uma agenda.",
[("d[chave]","lê (erro se não existir)"),("get(k, padrão)","lê sem erro"),("d[k] = v","cria ou troca"),("keys values items","percorrem"),("pop popitem del clear","removem"),("update  d1 | d2","juntam"),("setdefault","cria se não existir"),("dict.fromkeys","várias chaves com um valor"),("k in d","a chave existe?")],
'''d = {"nome": "Ana", "idade": 20}
d["cidade"] = "SP"
print(d["nome"], d.get("x", "não tem"), "idade" in d)
for chave, valor in d.items():
    print(chave, "->", valor)
d.pop("cidade"); d.setdefault("pontos", 0)
d.update({"idade": 21})
print(d | {"ok": True}, list(d.keys()), list(d.values()))
print(dict.fromkeys("abc", 0))''',"",
"d['x'] sem existir: KeyError. Use get.",
"Conte as letras de 'banana'.",'''c = {}
for letra in "banana":
    c[letra] = c.get(letra, 0) + 1
print(c)''')

add(I,"Comprehensions","Criam coleções em uma linha, juntando for e if.",
[("[x for x in s]","lista"),("[x for x in s if c]","com filtro"),("[a if c else b for x in s]","com escolha"),("[... for a in A for b in B]","dois laços"),("{x for x in s}","conjunto"),("{k: v for ...}","dicionário"),("(x for x in s)","gerador, economiza memória")],
'''q = [n**2 for n in range(6)]
pares = [n for n in range(10) if n % 2 == 0]
tipo = ["par" if n % 2 == 0 else "ímpar" for n in range(4)]
duplas = [(a, b) for a in "ab" for b in range(2)]
print(q, pares, tipo, duplas)
print({n % 3 for n in range(9)})
print({n: n*n for n in range(4)})
print(sum(n for n in range(101)))''',"",
"Fazer comprehension enorme. Se ficar difícil de ler, use for normal.",
"Deixe em maiúsculas os nomes com mais de 3 letras.",'''nomes = ["ana", "carla", "joão"]
print([n.upper() for n in nomes if len(n) > 3])''')

add(I,"Funções","Um bloco com nome, que você escreve uma vez e usa muitas.",
[("def nome():","cria"),("return","devolve (sem ele, None)"),("return a, b","devolve vários"),("f(x, y)","argumentos por posição"),("f(b=2, a=1)","por nome"),("def f(x=10)","valor padrão"),("*args","vários argumentos soltos (tupla)"),("**kwargs","vários nomeados (dicionário)"),("def f(a, /, b, *, c)","a só por posição, c só por nome"),("f(*lista, **dic)","espalha valores"),('"""docstring"""',"explica a função; veja com help()")],
'''def saudar(nome, frase="Oi"):
    """Devolve uma saudação."""
    return f"{frase}, {nome}"

def tudo(a, /, b, *args, c=0, **kwargs):
    return a, b, args, c, kwargs

def minmax(l):
    return min(l), max(l)

print(saudar("Ana"), "|", saudar(frase="Olá", nome="Bia"))
print(tudo(1, 2, 3, 4, c=5, z=6))
menor, maior = minmax([4, 9, 1])
print(menor, maior, saudar(*["Leo", "E aí"]), saudar.__doc__)''',"",
"def f(l=[]): a lista é compartilhada. Use l=None e crie dentro.",
"Crie uma função que devolve a média de vários números.",'''def media(*n):
    return sum(n) / len(n) if n else 0
print(media(6, 8, 10))''')

add(I,"Escopo, lambda e recursão","Onde cada variável existe e outras formas de usar funções.",
[("local / global","dentro da função / no arquivo"),("global x","altera a variável do arquivo"),("nonlocal x","altera a da função de fora"),("lambda x: x*2","função curta sem nome"),("map(f, s) filter(f, s)","transforma e filtra"),("sorted(key=lambda ...)","ordena por um critério"),("any() all()","algum? todos?"),("functools.reduce","acumula em um valor"),("recursão","função que chama a si mesma, com um ponto de parada"),("closure","função que lembra valores")],
'''from functools import reduce
total = 0
def somar(n):
    global total
    total += n

def contador():
    c = 0
    def mais():
        nonlocal c
        c += 1
        return c
    return mais

def fatorial(n):
    return 1 if n <= 1 else n * fatorial(n - 1)

somar(5); m = contador(); m()
nums = [3, 1, 4]
print(total, m(), fatorial(5))
print(list(map(lambda x: x*2, nums)), list(filter(lambda x: x > 2, nums)))
print(sorted(["bb", "a", "ccc"], key=len), any(n > 3 for n in nums), all(nums))
print(reduce(lambda a, b: a * b, nums))''',"",
"Recursão sem ponto de parada: RecursionError.",
"Ordene pessoas (nome, nota) pela maior nota.",'''p = [("Ana", 7), ("Bia", 9)]
print(sorted(p, key=lambda x: x[1], reverse=True))''')

add(I,"Erros e exceções","Trate problemas sem o programa quebrar. Leia o erro de baixo para cima.",
[("try / except","tenta e trata"),("except (A, B) as e","vários tipos, guardando o erro"),("else","roda se não houve erro"),("finally","roda sempre"),("raise ValueError('...')","cria um erro"),("raise ... from e","guarda a causa"),("class MeuErro(Exception)","erro próprio"),("comuns","SyntaxError, NameError, TypeError, ValueError, KeyError, IndexError, ZeroDivisionError, FileNotFoundError, AttributeError"),("breakpoint()","pausa para investigar")],
'''class SaldoErro(Exception):
    pass

def sacar(saldo, v):
    if v > saldo:
        raise SaldoErro("saldo insuficiente")
    return saldo - v

try:
    n = int(input("Número: "))
    print(10 / n)
except (ValueError, ZeroDivisionError) as e:
    print("Erro:", e)
else:
    print("deu certo")
finally:
    print("sempre roda")

try:
    sacar(10, 50)
except SaldoErro as e:
    print(e)''',"0\n",
"Usar except: vazio, que esconde qualquer erro.",
"Peça um número até a pessoa digitar certo.",'''while True:
    try:
        n = int(input("Número: "))
        break
    except ValueError:
        print("Tente de novo")''')

add(I,"Arquivos, JSON e CSV","Salve dados para não perder quando o programa fechar.",
[('"r" "w" "a" "x"',"ler, sobrescrever, acrescentar, criar novo"),('"b" "+"',"binário; ler e escrever"),("with open(...) as f","fecha sozinho"),('encoding="utf-8"',"acentos certos"),("read readline readlines","leem"),("write writelines","escrevem"),("pathlib.Path","exists, mkdir, read_text, write_text, glob, unlink"),("json.dump/load dumps/loads","dados em JSON"),("csv.writer / DictReader","planilhas CSV")],
'''import json, csv
from pathlib import Path
with open("notas.txt", "w", encoding="utf-8") as f:
    f.write("linha 1\\n")
with open("notas.txt", "a", encoding="utf-8") as f:
    f.writelines(["linha 2\\n"])
with open("notas.txt", encoding="utf-8") as f:
    for linha in f:
        print(linha.strip())
Path("d.json").write_text(json.dumps({"nome": "João"}, ensure_ascii=False), encoding="utf-8")
print(json.loads(Path("d.json").read_text(encoding="utf-8")), Path("d.json").exists())
with open("p.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["nome", "nota"]); w.writerow(["Ana", 9])
with open("p.csv", encoding="utf-8") as f:
    print(list(csv.DictReader(f)))''',"",
"Abrir com 'w' um arquivo que você queria manter: o conteúdo é apagado.",
"Salve uma lista de tarefas, uma por linha.",'''tarefas = ["estudar", "treinar"]
with open("t.txt", "w", encoding="utf-8") as f:
    f.write("\\n".join(tarefas))''')

add(I,"Módulos, pip e venv","Reaproveite código seu e de outras pessoas.",
[("import m","usa m.funcao()"),("from m import f","traz só f"),("import m as x","apelido"),("pacote","pasta com módulos e __init__.py"),('if __name__ == "__main__":',"roda só quando o arquivo é executado"),("python -m venv .venv","ambiente separado por projeto"),("ativar",".venv\\Scripts\\activate (Windows) ou source .venv/bin/activate"),("pip install nome","instala; pip uninstall, pip list"),("pip freeze > requirements.txt","anota dependências; pip install -r instala"),("dir() help()","exploram um módulo")],
'''import math as m
from random import choice

def principal():
    print(m.pi, choice(["a"]))

if __name__ == "__main__":
    principal()
    print("sqrt" in dir(m))''',"",
"Chamar seu arquivo de random.py ou math.py: ele esconde o módulo verdadeiro.",
"Importe só sqrt e use com 81.",'''from math import sqrt
print(sqrt(81))''')

add(I,"Biblioteca padrão","Ferramentas que já vêm com o Python.",
[("random","randint, choice, shuffle, sample"),("secrets","sorteio seguro para senhas"),("datetime","date, datetime, timedelta, strftime, strptime"),("time","sleep, medir tempo"),("collections","Counter, defaultdict, deque"),("itertools","product, permutations, combinations, chain, groupby"),("re","search, findall, sub (padrões de texto)"),("os / sys / shutil","sistema, argumentos, copiar arquivos"),("statistics","mean, median, mode"),("argparse / logging","comandos no terminal e registros")],
'''import random, re, statistics, sys
from datetime import date, timedelta
from collections import Counter, defaultdict, deque
from itertools import combinations
random.seed(1)
print(random.randint(1, 6), random.choice("abc"))
print(date(2026, 1, 1) + timedelta(days=30), date.today().strftime("%d/%m/%Y"))
print(Counter("banana").most_common(2))
g = defaultdict(list); g["a"].append(1)
f = deque([1, 2]); f.appendleft(0)
print(dict(g), f, list(combinations("abc", 2)))
print(re.findall(r"\\d+", "a1 b22"), re.sub(r"\\s+", " ", "a    b"))
print(statistics.mean([1, 2, 3]), sys.version_info.major)''',"",
"Reescrever algo que já existe pronto. Procure antes na documentação.",
"Sorteie 6 números diferentes de 1 a 60.",'''import random
print(sorted(random.sample(range(1, 61), 6)))''')

add(A,"Classes e objetos","Classe é o molde; objeto é o que sai do molde.",
[("class Nome:","cria o molde"),("__init__","roda ao criar o objeto"),("self","o próprio objeto"),("atributo / método","dado / ação"),("atributo de classe","compartilhado por todos"),("@classmethod","recebe a classe (cls)"),("@staticmethod","não recebe nem self nem cls"),("@property / setter","método usado como atributo, com validação"),("_x  __x","privado por convenção / nome embaralhado"),("__str__ __repr__","como o objeto aparece")],
'''class Conta:
    banco = "Py"
    def __init__(self, dono, saldo=0):
        self.dono = dono
        self.saldo = saldo
    @property
    def saldo(self):
        return self._saldo
    @saldo.setter
    def saldo(self, v):
        if v < 0:
            raise ValueError("negativo")
        self._saldo = v
    def depositar(self, v):
        self.saldo += v
    @classmethod
    def vip(cls, dono):
        return cls(dono, 100)
    @staticmethod
    def valido(v):
        return v > 0
    def __str__(self):
        return f"{self.dono}: {self.saldo}"

c = Conta.vip("Ana"); c.depositar(50)
print(c, Conta.valido(-1), c.banco)''',"",
"Esquecer o self no método: TypeError.",
"Crie a classe Cachorro com nome e o método latir.",'''class Cachorro:
    def __init__(self, nome):
        self.nome = nome
    def latir(self):
        return f"{self.nome}: au au"
print(Cachorro("Rex").latir())''')

add(A,"Herança, dataclass e métodos especiais","Uma classe pode aproveitar outra e se comportar como os tipos do Python.",
[("class B(A):","herda"),("super().__init__()","chama a classe mãe"),("sobrescrever","refazer um método"),("herança múltipla / MRO","várias mães; ordem em B.__mro__"),("polimorfismo","mesmo método, respostas diferentes"),("ABC @abstractmethod","obriga as filhas a criar"),("@dataclass","cria __init__, __repr__ e __eq__"),("Enum","opções fixas"),("__len__ __getitem__ __iter__","agir como coleção"),("__eq__ __lt__ __add__","comparar e somar"),("__slots__","limita atributos")],
'''from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from enum import Enum

class Animal(ABC):
    def __init__(self, nome):
        self.nome = nome
    @abstractmethod
    def som(self): ...

class Gato(Animal):
    def __init__(self, nome):
        super().__init__(nome)
    def som(self):
        return "miau"

class Cor(Enum):
    AZUL = 1

@dataclass(order=True)
class Item:
    preco: float
    tags: list = field(default_factory=list)
    def __add__(self, o):
        return Item(self.preco + o.preco)

print(Gato("Mia").som(), Cor.AZUL.name)
print(Item(2) + Item(3), Item(1) < Item(2))''',"",
"Não chamar super().__init__ e ficar sem os atributos da mãe.",
"Crie uma dataclass Aluno com nome e nota.",'''from dataclasses import dataclass
@dataclass
class Aluno:
    nome: str
    nota: float
print(Aluno("Ana", 9))''')

add(A,"Iteradores, geradores, decoradores e with","Recursos para código eficiente e reutilizável.",
[("iter() next()","pegam um item por vez"),("__iter__ __next__","seu próprio iterador"),("yield","gerador: entrega e pausa"),("yield from","repassa outro gerador"),("@decorador","envolve uma função"),("functools.wraps","mantém nome e docstring"),("lru_cache","guarda resultados"),("__enter__ __exit__","seu próprio with"),("@contextmanager","with com yield")],
'''from functools import wraps, lru_cache
from contextlib import contextmanager

def pares(n):
    for i in range(0, n, 2):
        yield i

def avisar(f):
    @wraps(f)
    def novo(*a, **k):
        print("chamando", f.__name__)
        return f(*a, **k)
    return novo

@avisar
def dobro(x):
    return x * 2

@lru_cache
def fib(n):
    return n if n < 2 else fib(n-1) + fib(n-2)

@contextmanager
def bloco():
    print("entrou")
    try:
        yield
    finally:
        print("saiu")

g = pares(10)
print(next(g), list(g))
with bloco():
    print(dobro(4), fib(40))''',"",
"Usar o mesmo gerador duas vezes: na segunda ele está vazio.",
"Faça um gerador de contagem regressiva.",'''def regressiva(n):
    while n:
        yield n
        n -= 1
print(list(regressiva(3)))''')

add(A,"Tipos e testes","Dicas de tipo ajudam a ler; testes provam que funciona. O Python não obriga os tipos ao rodar.",
[("x: int  -> str","anota variável e retorno"),("list[int] dict[str, int]","coleções"),("int | None","um ou outro"),("Callable, Any, TypedDict, Protocol","módulo typing"),("mypy / pyright","conferem os tipos"),("assert","falha se for falso"),("unittest","testes da biblioteca padrão"),("pytest","testes simples (instale com pip)"),("ruff / black","revisam e formatam (PEP 8)")],
'''import unittest

def soma(a: int, b: int = 0) -> int:
    return a + b

def achar(l: list[str], x: str) -> int | None:
    return l.index(x) if x in l else None

class Testes(unittest.TestCase):
    def test_soma(self):
        self.assertEqual(soma(2, 3), 5)
    def test_achar(self):
        self.assertIsNone(achar([], "a"))

assert soma(1, 1) == 2
unittest.main(argv=["x"], exit=False)''',"",
"Testar só o caso fácil. Teste vazio, zero e entrada errada.",
"Escreva dois asserts para uma função dobro.",'''def dobro(n): return n * 2
assert dobro(2) == 4
assert dobro(0) == 0''')

add(A,"Assíncrono e paralelo","Faça várias tarefas sem ficar esperando uma de cada vez.",
[("async def","função assíncrona"),("await","espera sem travar"),("asyncio.run()","inicia"),("gather / TaskGroup","várias juntas"),("asyncio.timeout","limite de tempo (3.11+)"),("threading","bom para espera de rede e disco"),("multiprocessing","bom para contas pesadas"),("concurrent.futures","jeito simples de usar os dois")],
'''import asyncio
from concurrent.futures import ThreadPoolExecutor

async def tarefa(nome, t):
    await asyncio.sleep(t)
    return nome

async def main():
    print(await asyncio.gather(tarefa("a", 0.2), tarefa("b", 0.1)))

asyncio.run(main())
with ThreadPoolExecutor() as ex:
    print(list(ex.map(lambda x: x*x, [1, 2, 3])))''',"",
"Usar time.sleep dentro de async: trava tudo. Use asyncio.sleep.",
"Rode três tarefas assíncronas juntas.",'''import asyncio
async def t(n):
    await asyncio.sleep(0.1)
    return n
async def main():
    print(await asyncio.gather(t(1), t(2), t(3)))
asyncio.run(main())''')

add(A,"Banco de dados e internet","Guarde dados em SQLite e converse com APIs.",
[("sqlite3.connect","abre o banco"),("execute com ?","consulta segura"),("fetchone fetchall","pegam resultados"),("commit / with con","salvam"),("SELECT INSERT UPDATE DELETE","comandos SQL"),("urllib.request","acessa a web sem instalar nada"),("requests / httpx","mais fácil (pip)"),("FastAPI / Flask / Django","criar sites e APIs"),("pandas / matplotlib","dados e gráficos"),("os.environ","guarde senhas fora do código")],
'''import sqlite3, os
con = sqlite3.connect(":memory:")
with con:
    con.execute("CREATE TABLE aluno (nome TEXT, nota REAL)")
    con.execute("INSERT INTO aluno VALUES (?, ?)", ("Ana", 9))
    con.execute("UPDATE aluno SET nota = ? WHERE nome = ?", (10, "Ana"))
print(con.execute("SELECT * FROM aluno").fetchall())
con.close()
print(os.environ.get("MINHA_CHAVE", "sem chave"))''',"",
"Montar SQL juntando texto do usuário: abre falha de SQL injection. Use ?.",
"Crie uma tabela de tarefas e insira uma.",'''import sqlite3
c = sqlite3.connect(":memory:")
c.execute("CREATE TABLE t (nome TEXT)")
c.execute("INSERT INTO t VALUES (?)", ("estudar",))
print(c.execute("SELECT * FROM t").fetchall())''')

add(A,"Projeto final: agenda de tarefas","Junte tudo: repetição, condição, funções, listas, dicionários, arquivos e erros. Digite, rode e depois mude.",
[("Nível 1","adivinhe o número; calculadora; tabuada"),("Nível 2","agenda de contatos; controle de gastos em CSV"),("Nível 3","API de tarefas com banco; robô que organiza arquivos"),("Git","salve cada versão do projeto"),("docs.python.org/pt-br","documentação oficial em português")],
'''import json
from pathlib import Path
ARQ = Path("tarefas.json")

def carregar():
    return json.loads(ARQ.read_text("utf-8")) if ARQ.exists() else []

def salvar(t):
    ARQ.write_text(json.dumps(t, ensure_ascii=False), "utf-8")

tarefas = carregar()
while True:
    op = input("[a]dicionar [l]istar [r]emover [s]air: ").lower()
    match op:
        case "a":
            tarefas.append(input("Tarefa: "))
        case "l":
            for i, t in enumerate(tarefas, 1):
                print(i, t)
        case "r":
            try:
                n = int(input("Número: "))
                if n < 1:
                    raise IndexError
                tarefas.pop(n - 1)
            except (ValueError, IndexError):
                print("Número inválido")
        case "s":
            break
        case _:
            print("Opção inválida")
    salvar(tarefas)''',"a\nestudar\nl\nr\n9\nr\n1\ns\n",
"Querer fazer tudo de uma vez. Faça uma opção, teste, siga.",
"Adivinhe o número: repita até acertar, dizendo maior ou menor.",'''import random
alvo = random.randint(1, 20)
while (n := int(input("Chute: "))) != alvo:
    print("maior" if alvo > n else "menor")
print("Acertou!")''')
