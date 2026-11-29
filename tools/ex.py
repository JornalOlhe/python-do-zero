# E[licao] = [(enunciado, resposta, casos, exigir)]
# caso = (preparo, entradas, saida_esperada, teste)
def o(out, inp=(), pre=""): return (pre, list(inp), out, None)
def t(test, inp=(), pre=""): return (pre, list(inp), None, test)
E = {}
E[1]=[
("Mostre exatamente: Olá, Python!",'print("Olá, Python!")',[o("Olá, Python!")],[]),
("Mostre 1, 2 e 3, um em cada linha.",'print(1)\nprint(2)\nprint(3)',[o("1\n2\n3")],[]),
("Use um único print para mostrar duas linhas: Bom e dia.",'print("Bom\\ndia")',[o("Bom\ndia")],[])]
E[2]=[
("Leia um nome e mostre: Oi, NOME",'n = input()\nprint("Oi,", n)',[o("Oi, Ana",["Ana"]),o("Oi, Leo",["Leo"])],[]),
("Mostre a-b-c usando print com sep.",'print("a","b","c",sep="-")',[o("a-b-c")],[]),
("Leia nome e cidade (nessa ordem) e mostre: NOME mora em CIDADE",'n = input()\nc = input()\nprint(n, "mora em", c)',[o("Ana mora em Recife",["Ana","Recife"]),o("Bia mora em Natal",["Bia","Natal"])],[])]
E[3]=[
("Crie idade = 20 e altura = 1.75.",'idade = 20\naltura = 1.75',[t("assert idade == 20 and altura == 1.75")],[]),
("As variáveis x e y já existem. Troque os valores delas.",'x, y = y, x',[t("assert (x,y)==(9,5)",pre="x,y=5,9"),t("assert (x,y)==(2,1)",pre="x,y=1,2")],[]),
("A variável v já existe. Mostre só o nome do tipo dela (ex.: int).",'print(type(v).__name__)',[o("int",pre="v=3"),o("str",pre="v='a'"),o("float",pre="v=1.5")],[])]
E[4]=[
("Leia dois inteiros e mostre a soma.",'print(int(input()) + int(input()))',[o("5",["2","3"]),o("30",["10","20"])],[]),
("Leia um preço e mostre com 10% de desconto, arredondado em 2 casas.",'p = float(input())\nprint(round(p*0.9, 2))',[o("90.0",["100"]),o("45.45",["50.5"])],[]),
("Leia um total de minutos e mostre horas e minutos, ex.: 2h 5min",'m = int(input())\nh, r = divmod(m, 60)\nprint(f"{h}h {r}min")',[o("2h 5min",["125"]),o("0h 45min",["45"])],[])]
E[5]=[
("n já existe. Mostre True se for par e False se for ímpar.",'print(n % 2 == 0)',[o("True",pre="n=8"),o("False",pre="n=7")],[]),
("a e b já existem. Mostre a divisão inteira e, na outra linha, o resto.",'print(a // b)\nprint(a % b)',[o("3\n2",pre="a,b=17,5"),o("5\n0",pre="a,b=10,2")],[]),
("n já existe. Mostre True se estiver entre 10 e 20 (incluindo) e for múltiplo de 5.",'print(10 <= n <= 20 and n % 5 == 0)',[o("True",pre="n=15"),o("False",pre="n=25"),o("False",pre="n=12"),o("True",pre="n=10")],[])]
E[6]=[
("t já existe. Mostre o texto ao contrário.",'print(t[::-1])',[o("avaj",pre="t='java'"),o("oi",pre="t='io'")],[]),
("p já existe. Mostre True se for palíndromo, senão False.",'print(p == p[::-1])',[o("True",pre="p='arara'"),o("False",pre="p='casa'")],[]),
("nome já existe, com espaços sobrando. Mostre limpo e com iniciais maiúsculas.",'print(nome.strip().title())',[o("Ana Silva",pre="nome='  ana silva '"),o("Leo Souza",pre="nome='LEO SOUZA  '")],[])]
E[7]=[
("Leia um inteiro e mostre positivo, negativo ou zero.",'n=int(input())\nif n>0: print("positivo")\nelif n<0: print("negativo")\nelse: print("zero")',[o("positivo",["4"]),o("negativo",["-2"]),o("zero",["0"])],["If"]),
("Leia uma nota: 7 ou mais Aprovado; 5 até menos de 7 Recuperação; menos de 5 Reprovado.",'n=float(input())\nif n>=7: print("Aprovado")\nelif n>=5: print("Recuperação")\nelse: print("Reprovado")',[o("Aprovado",["7"]),o("Recuperação",["5"]),o("Reprovado",["4.9"])],["If"]),
("Leia três inteiros e mostre o maior, sem usar max.",'a=int(input()); b=int(input()); c=int(input())\nm=a\nif b>m: m=b\nif c>m: m=c\nprint(m)',[o("9",["1","9","3"]),o("8",["8","2","3"]),o("-1",["-5","-3","-1"])],["If","!max"])]
E[8]=[
("n já existe (1, 2 ou 3). Com match, mostre um, dois ou três.",'match n:\n    case 1: print("um")\n    case 2: print("dois")\n    case 3: print("três")',[o("um",pre="n=1"),o("dois",pre="n=2"),o("três",pre="n=3")],["Match"]),
("dia já existe. Com match: sábado ou domingo mostre folga; outro mostre trabalho.",'match dia:\n    case "sábado" | "domingo": print("folga")\n    case _: print("trabalho")',[o("folga",pre="dia='sábado'"),o("folga",pre="dia='domingo'"),o("trabalho",pre="dia='terça'")],["Match"]),
("p já existe (lista [x, y]). Com match: [0, 0] mostre origem; [0, y] eixo y; [x, 0] eixo x; outro ponto.",'match p:\n    case [0, 0]: print("origem")\n    case [0, _]: print("eixo y")\n    case [_, 0]: print("eixo x")\n    case _: print("ponto")',[o("origem",pre="p=[0,0]"),o("eixo y",pre="p=[0,3]"),o("eixo x",pre="p=[2,0]"),o("ponto",pre="p=[1,1]")],["Match"])]
E[9]=[
("n já existe. Com while, conte de n até 1, um por linha.",'while n > 0:\n    print(n)\n    n -= 1',[o("5\n4\n3\n2\n1",pre="n=5"),o("2\n1",pre="n=2")],["While"]),
("Leia inteiros até vir 0 e mostre a soma.",'total=0\nwhile (n := int(input())) != 0:\n    total += n\nprint(total)',[o("9",["4","5","0"]),o("0",["0"])],["While"]),
("A variável alvo já existe. Leia chutes até acertar, mostrando maior ou menor; no fim mostre acertou.",'while (n := int(input())) != alvo:\n    print("maior" if alvo > n else "menor")\nprint("acertou")',[o("maior\nmenor\nacertou",["3","9","7"],"alvo=7"),o("acertou",["2"],"alvo=2")],["While"])]
E[10]=[
("n já existe. Mostre a tabuada de 1 a 10 no formato: 7 x 1 = 7",'for i in range(1, 11):\n    print(f"{n} x {i} = {n*i}")',[o("\n".join(f"7 x {i} = {7*i}" for i in range(1,11)),pre="n=7"),o("\n".join(f"3 x {i} = {3*i}" for i in range(1,11)),pre="n=3")],["For"]),
("n já existe. Com for, some de 1 até n e mostre (sem usar sum).",'s=0\nfor i in range(1, n+1): s+=i\nprint(s)',[o("15",pre="n=5"),o("5050",pre="n=100")],["For","!sum"]),
("n já existe. Desenhe uma escada de * com n linhas (1, 2, 3...).",'for i in range(1, n+1):\n    print("*"*i)',[o("*\n**\n***",pre="n=3"),o("*",pre="n=1")],["For"])]
E[11]=[
("nums já existe. Adicione 100 no fim e remova o primeiro item.",'nums.append(100)\ndel nums[0]',[t("assert nums == [2,3,100]",pre="nums=[1,2,3]"),t("assert nums == [100]",pre="nums=[5]")],[]),
("nums já existe. Mostre a soma só dos pares.",'print(sum(n for n in nums if n % 2 == 0))',[o("6",pre="nums=[1,2,3,4]"),o("0",pre="nums=[1,3]")],[]),
("nums já existe. Crie ordem com os valores do maior para o menor, sem mudar nums.",'ordem = sorted(nums, reverse=True)',[t("assert ordem==[3,2,1] and nums==[2,3,1]",pre="nums=[2,3,1]")],[])]
E[12]=[
("pessoa já existe: (nome, idade, uf). Desempacote em nome, idade, uf.",'nome, idade, uf = pessoa',[t("assert (nome,idade,uf)==('Ana',17,'SP')",pre="pessoa=('Ana',17,'SP')")],[]),
("Crie a tupla t com um único item: 5.",'t = (5,)',[t("assert t == (5,) and isinstance(t, tuple)")],[]),
("t já existe. Mostre quantas vezes o 1 aparece.",'print(t.count(1))',[o("3",pre="t=(1,2,1,1)"),o("0",pre="t=(2,)")],[])]
E[13]=[
("l já existe. Crie u como um conjunto sem repetidos.",'u = set(l)',[t("assert u == {1,2,3} and isinstance(u,set)",pre="l=[1,2,2,3,3]")],[]),
("a e b são conjuntos. Crie comuns com o que há nos dois.",'comuns = a & b',[t("assert comuns == {3}",pre="a,b={1,2,3},{3,4}")],[]),
("a e b são conjuntos. Crie so_um com o que está em apenas um deles.",'so_um = a ^ b',[t("assert so_um == {1,2,4}",pre="a,b={1,2,3},{3,4}")],[])]
E[14]=[
("Crie d com as chaves nome (Ana) e idade (20).",'d = {"nome": "Ana", "idade": 20}',[t("assert d == {'nome':'Ana','idade':20}")],[]),
("palavra já existe. Crie c contando cada letra.",'c = {}\nfor x in palavra:\n    c[x] = c.get(x, 0) + 1',[t("assert dict(c)=={'b':1,'a':3,'n':2}",pre="palavra='banana'"),t("assert dict(c)=={'o':2,'v':1}",pre="palavra='ovo'")],[]),
("notas já existe (nome: nota). Mostre o nome com a maior nota.",'print(max(notas, key=notas.get))',[o("Bia",pre="notas={'Ana':7,'Bia':9}"),o("Leo",pre="notas={'Leo':10,'Bia':9}")],[])]
E[15]=[
("Com comprehension, crie q com os quadrados de 1 a 5.",'q = [n*n for n in range(1,6)]',[t("assert q == [1,4,9,16,25]")],["ListComp"]),
("nomes já existe. Crie g com os de mais de 3 letras em maiúsculas.",'g = [n.upper() for n in nomes if len(n) > 3]',[t("assert g == ['CARLA','JOÃO']",pre="nomes=['ana','carla','joão']")],["ListComp"]),
("palavras já existe. Crie d: palavra -> tamanho, com dict comprehension.",'d = {p: len(p) for p in palavras}',[t("assert d == {'oi':2,'casa':4}",pre="palavras=['oi','casa']")],["DictComp"])]
E[16]=[
("Crie dobro(n) que devolve o dobro.",'def dobro(n):\n    return n * 2',[t("assert dobro(4)==8 and dobro(-1)==-2")],["FunctionDef"]),
("Crie media(*n) que devolve a média; sem números, devolve 0.",'def media(*n):\n    return sum(n)/len(n) if n else 0',[t("assert media(6,8,10)==8 and media()==0 and media(5)==5")],["FunctionDef"]),
("Crie saudar(nome, frase='Oi') que devolve 'Oi, Ana'.",'def saudar(nome, frase="Oi"):\n    return f"{frase}, {nome}"',[t("assert saudar('Ana')=='Oi, Ana' and saudar('Bia','Olá')=='Olá, Bia'")],["FunctionDef"])]
E[17]=[
("Crie fatorial(n) usando recursão.",'def fatorial(n):\n    return 1 if n <= 1 else n * fatorial(n-1)',[t("assert fatorial(0)==1 and fatorial(5)==120")],["FunctionDef","!For","!While","!factorial"]),
("p já existe: lista de (nome, nota). Crie r ordenada pela maior nota, usando lambda.",'r = sorted(p, key=lambda x: x[1], reverse=True)',[t("assert r==[('Bia',9),('Ana',7)]",pre="p=[('Ana',7),('Bia',9)]")],["Lambda"]),
("Crie contador() que devolve uma função; cada chamada dela devolve 1, 2, 3...",'def contador():\n    c = 0\n    def mais():\n        nonlocal c\n        c += 1\n        return c\n    return mais',[t("f=contador(); assert [f(),f(),f()]==[1,2,3]; assert contador()()==1")],["FunctionDef"])]
E[18]=[
("Crie dividir(a, b) que devolve None se b for zero, usando try.",'def dividir(a, b):\n    try:\n        return a / b\n    except ZeroDivisionError:\n        return None',[t("assert dividir(6,2)==3 and dividir(1,0) is None")],["Try"]),
("Leia até vir um inteiro válido e mostre o dobro dele.",'while True:\n    try:\n        n = int(input())\n        break\n    except ValueError:\n        pass\nprint(n*2)',[o("8",["abc","4"]),o("10",["5"])],["Try"]),
("Crie sacar(saldo, v): dá ValueError se v for maior que saldo; senão devolve o resto.",'def sacar(saldo, v):\n    if v > saldo:\n        raise ValueError("saldo insuficiente")\n    return saldo - v',[t("assert sacar(10,4)==6\ntry:\n    sacar(1,5)\nexcept ValueError:\n    pass\nelse:\n    raise AssertionError('deveria dar ValueError')")],["Raise"])]
E[19]=[
("Escreva Python no arquivo a.txt.",'with open("a.txt","w",encoding="utf-8") as f:\n    f.write("Python")',[t("assert open('a.txt',encoding='utf-8').read().strip()=='Python'")],[]),
("O arquivo n.txt já existe, com um número por linha. Mostre a soma.",'with open("n.txt") as f:\n    print(sum(int(l) for l in f))',[o("6",pre="open('n.txt','w').write('1\\n2\\n3\\n')"),o("10",pre="open('n.txt','w').write('10\\n')")],[]),
("d já existe. Salve em d.json.",'import json\nwith open("d.json","w") as f:\n    json.dump(d, f)',[t("import json; assert json.load(open('d.json'))=={'a':1}",pre="d={'a':1}")],[])]
E[20]=[
("Importe sqrt do módulo math e mostre a raiz de 81.",'from math import sqrt\nprint(sqrt(81))',[o("9.0")],["ImportFrom"]),
("Importe math como m e crie area com a área do círculo de raio r (já existe).",'import math as m\narea = m.pi * r**2',[t("import math; assert abs(area-math.pi*4)<1e-6",pre="r=2")],["Import"]),
("a e b já existem. Mostre o maior divisor comum usando math.",'import math\nprint(math.gcd(a,b))',[o("6",pre="a,b=12,18"),o("1",pre="a,b=7,5")],["Import"])]
E[21]=[
("Crie nums com 6 números diferentes de 1 a 60.",'import random\nnums = random.sample(range(1,61),6)',[t("assert len(nums)==6 and len(set(nums))==6 and all(1<=n<=60 for n in nums)")],["Import"]),
("t já existe. Mostre a letra mais comum, usando Counter.",'from collections import Counter\nprint(Counter(t).most_common(1)[0][0])',[o("a",pre="t='banana'"),o("o",pre="t='ovo'")],["ImportFrom"]),
("t já existe. Crie n com a lista dos números (texto) achados, usando re.",'import re\nn = re.findall(r"\\d+", t)',[t("assert n==['12','7']",pre="t='ab12 c7'")],["Import"])]
E[22]=[
("Crie a classe Cachorro(nome) com latir() que devolve 'Rex: au au'.",'class Cachorro:\n    def __init__(self, nome):\n        self.nome = nome\n    def latir(self):\n        return f"{self.nome}: au au"',[t("assert Cachorro('Rex').latir()=='Rex: au au' and Cachorro('Bob').latir()=='Bob: au au'")],["ClassDef"]),
("Crie Conta com saldo inicial 0, depositar(v) e sacar(v) (só saca se houver saldo).",'class Conta:\n    def __init__(self):\n        self.saldo = 0\n    def depositar(self, v):\n        self.saldo += v\n    def sacar(self, v):\n        if v <= self.saldo:\n            self.saldo -= v',[t("c=Conta(); c.depositar(10); c.sacar(3); c.sacar(100); assert c.saldo==7; assert Conta().saldo==0")],["ClassDef"]),
("Crie Quadrado(lado) com a propriedade area (use @property).",'class Quadrado:\n    def __init__(self, lado):\n        self.lado = lado\n    @property\n    def area(self):\n        return self.lado**2',[t("q=Quadrado(3); assert q.area==9; q.lado=4; assert q.area==16")],["ClassDef"])]
E[23]=[
("Crie a dataclass Aluno com nome e nota.",'from dataclasses import dataclass\n@dataclass\nclass Aluno:\n    nome: str\n    nota: float',[t("assert Aluno('Ana',9)==Aluno('Ana',9) and Aluno('Ana',9).nota==9")],["ClassDef"]),
("Crie Animal com falar() devolvendo '...' e Gato que herda e devolve 'miau'.",'class Animal:\n    def falar(self): return "..."\nclass Gato(Animal):\n    def falar(self): return "miau"',[t("assert issubclass(Gato,Animal) and Gato().falar()=='miau' and Animal().falar()=='...'")],["ClassDef"]),
("Crie Time(lista) em que len(time) devolve a quantidade de pessoas.",'class Time:\n    def __init__(self, l): self.l = l\n    def __len__(self): return len(self.l)',[t("assert len(Time(['a','b']))==2 and len(Time([]))==0")],["ClassDef"])]
E[24]=[
("Crie o gerador regressiva(n): n, n-1, ..., 1.",'def regressiva(n):\n    while n > 0:\n        yield n\n        n -= 1',[t("import inspect; assert inspect.isgeneratorfunction(regressiva); assert list(regressiva(3))==[3,2,1]")],["Yield"]),
("Crie o decorador dobrar, que dobra o resultado da função.",'def dobrar(f):\n    def novo(*a, **k):\n        return f(*a, **k) * 2\n    return novo',[t("@dobrar\ndef s(a,b): return a+b\nassert s(1,2)==6")],["FunctionDef"]),
("Crie o gerador pares(): números pares sem fim, começando em 0.",'def pares():\n    n = 0\n    while True:\n        yield n\n        n += 2',[t("g=pares(); assert [next(g) for _ in range(4)]==[0,2,4,6]")],["Yield"])]
E[25]=[
("Crie soma com tipos: dois int, devolve int.",'def soma(a: int, b: int) -> int:\n    return a + b',[t("assert soma(2,3)==5; assert soma.__annotations__=={'a':int,'b':int,'return':int}")],["FunctionDef"]),
("A função triplo já existe. Escreva pelo menos dois assert que a testem.",'assert triplo(2) == 6\nassert triplo(0) == 0',[t("pass",pre="def triplo(n): return n*3")],["Assert","Assert"]),
("Crie primeiro(l: list) que devolve o primeiro item ou None se vazia.",'def primeiro(l: list):\n    return l[0] if l else None',[t("assert primeiro([4,5])==4 and primeiro([]) is None and primeiro([0])==0")],["FunctionDef"])]
E[26]=[
("Crie a função assíncrona ola() que devolve 'oi'.",'async def ola():\n    return "oi"',[t("import asyncio; assert asyncio.run(ola())=='oi'")],["AsyncFunctionDef"]),
("Crie async dobro(n): espera 0.1 segundo e devolve o dobro.",'import asyncio\nasync def dobro(n):\n    await asyncio.sleep(0.1)\n    return n*2',[t("import asyncio; assert asyncio.run(dobro(4))==8")],["AsyncFunctionDef","Await"]),
("Crie async todos(l) que usa gather para dobrar todos os itens juntos e devolve a lista.",'import asyncio\nasync def d(n):\n    await asyncio.sleep(0.1)\n    return n*2\nasync def todos(l):\n    return await asyncio.gather(*(d(n) for n in l))',[t("import asyncio; assert list(asyncio.run(todos([1,2,3])))==[2,4,6]")],["AsyncFunctionDef","Await"])]
P="import sqlite3\ncon=sqlite3.connect(':memory:')\ncon.execute('create table aluno(nome text, nota real)')\n"
E[27]=[
("con já está conectado, com a tabela aluno(nome, nota). Insira Ana com nota 9.",'con.execute("INSERT INTO aluno VALUES (?, ?)", ("Ana", 9))',[t("assert con.execute('select * from aluno').fetchall()==[('Ana',9.0)]",pre=P)],[]),
("A tabela tem alunos. Crie r com a lista dos que têm nota 7 ou mais (fetchall, só o nome).",'r = con.execute("SELECT nome FROM aluno WHERE nota >= ?", (7,)).fetchall()',[t("assert r==[('Bia',)]",pre=P+"con.executemany('insert into aluno values(?,?)',[('Ana',5),('Bia',8)])")],[]),
("nome e nota já existem. Mude a nota desse aluno com UPDATE e ?.",'con.execute("UPDATE aluno SET nota=? WHERE nome=?", (nota, nome))',[t("assert con.execute('select * from aluno order by nome').fetchall()==[('Ana',10.0),('Bia',8.0)]",pre=P+"con.executemany('insert into aluno values(?,?)',[('Ana',5),('Bia',8)])\nnome,nota='Ana',10")],[])]
E[28]=[
("tarefas já existe. Crie adicionar(t) que coloca a tarefa na lista.",'def adicionar(t):\n    tarefas.append(t)',[t("adicionar('b'); assert tarefas==['a','b']",pre="tarefas=['a']")],["FunctionDef"]),
("Crie remover(lista, n): remove o item de número n (começa em 1). Devolve True, ou False se não existir.",'def remover(lista, n):\n    if 1 <= n <= len(lista):\n        lista.pop(n-1)\n        return True\n    return False',[t("l=['a','b']; assert remover(l,1) is True and l==['b']; assert remover(l,0) is False and remover(l,9) is False and l==['b']")],["FunctionDef"]),
("Menu: leia comandos. add lê a próxima tarefa; sair encerra. No fim mostre as tarefas numeradas: 1 estudar",'tarefas=[]\nwhile (op := input()) != "sair":\n    if op == "add":\n        tarefas.append(input())\nfor i,t in enumerate(tarefas,1):\n    print(i,t)',[o("1 estudar\n2 treinar",["add","estudar","add","treinar","sair"]),o("1 ler",["add","ler","sair"])],["While"])]
