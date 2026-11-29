# Corretor dos exercícios (arquivo gerado: tools/nb.py)
import ast, asyncio, base64, builtins, contextlib, inspect, io, json, os, re, sys, tempfile, threading, time, unicodedata
from IPython import get_ipython
_TUDO = json.loads(base64.b64decode("__DADOS__"))
_EX, _OK = {}, set()

class _Parar(BaseException):
    pass

def _limpo(s):
    s = unicodedata.normalize("NFKD", s.lower())
    s = "".join(c for c in s if not unicodedata.combining(c))
    s = re.sub(r"(\d)\.0\b", r"\1", s)
    return "\n".join(" ".join(l.split()) for l in s.strip().splitlines() if l.strip())

def _sem_dados(arvore, preparo):
    """Tira do começo as variáveis já prontas na célula, para o teste usar os valores dele."""
    base = ast.parse(preparo).body
    prontas = [ast.dump(s) for s in base]
    def alvos(s):
        for t in getattr(s, "targets", []):
            yield from (t.elts if isinstance(t, ast.Tuple) else [t])
    nomes = {t.id for s in base for t in alvos(s) if isinstance(t, ast.Name)}
    def dado(s):
        if ast.dump(s) in prontas:
            return True
        if not isinstance(s, ast.Assign) or not all(isinstance(t, ast.Name) and t.id in nomes for t in alvos(s)):
            return False
        try:
            ast.literal_eval(s.value)
            return True
        except ValueError:
            return False
    while arvore.body and dado(arvore.body[0]):
        arvore.body.pop(0)
    return arvore

def _requisitos(arvore, exigir):
    nos = list(ast.walk(arvore))
    nomes = [type(n).__name__ for n in nos]
    usados = nomes + [n.id for n in nos if isinstance(n, ast.Name)] + [n.attr for n in nos if isinstance(n, ast.Attribute)]
    for r in set(exigir):
        if r.startswith("!"):
            if r[1:] in usados:
                return f"neste exercício não use {r[1:].lower()}."
        elif nomes.count(r) < exigir.count(r):
            return f"use o que foi pedido no enunciado ({r.lower()})."

def _executar(codigo, preparo, entradas, teste):
    ns, saida, erro, fila = {"__name__": "__main__"}, io.StringIO(), [], list(entradas)
    def entrada(msg=""):
        if not fila:
            raise _Parar("seu código pediu mais entradas do que devia (confira quando o laço para).")
        return fila.pop(0)
    def rodar():
        fim = time.time() + 4
        def vigia(*_):
            if time.time() > fim:
                raise _Parar("demorou demais: provável laço infinito.")
            return vigia
        try:
            exec(preparo, ns)
            ns["input"] = entrada
            sys.settrace(vigia)
            with contextlib.redirect_stdout(saida):
                c = eval(compile(codigo, "seu_codigo", "exec", flags=ast.PyCF_ALLOW_TOP_LEVEL_AWAIT), ns)
                if inspect.iscoroutine(c):
                    asyncio.run(c)
            if teste:
                with contextlib.redirect_stdout(io.StringIO()):
                    exec(teste, ns)
        except BaseException as e:
            erro.append(e)
        finally:
            sys.settrace(None)
    antes = os.getcwd()
    with tempfile.TemporaryDirectory() as pasta:
        os.chdir(pasta)
        try:
            th = threading.Thread(target=rodar, daemon=True)
            th.start()
            th.join(8)
            if th.is_alive():
                erro.append(_Parar("demorou demais: provável laço infinito."))
        finally:
            os.chdir(antes)
    return saida.getvalue(), erro[0] if erro else None

def _avaliar(n, codigo):
    ex = _EX[n]
    try:
        arvore = _sem_dados(ast.parse(codigo), ex["casos"][0][0])
    except SyntaxError as e:
        return False, f"Erro de escrita na linha {e.lineno}: {e.msg}. Confira parênteses, aspas, dois pontos e recuo."
    if not arvore.body:
        return False, "Falta o seu código. Escreva no final da célula."
    falta = _requisitos(arvore, ex["exigir"])
    for preparo, entradas, esperado, teste in ex["casos"]:
        saida, erro = _executar(arvore, preparo, entradas, teste)
        info = ""
        if preparo: info += f"\n\nValores usados no teste:\n{preparo}"
        if entradas: info += f"\n\nEntradas digitadas no teste: {entradas}"
        if isinstance(erro, AssertionError):
            return False, "O resultado ainda não está certo. Confira o enunciado. " + str(erro) + info
        if erro:
            dica = {"NameError": "Você usou um nome que não existe (confira a escrita).",
                    "TypeError": "Misturou tipos ou argumentos errados.",
                    "ValueError": "Um valor não pôde ser convertido ou usado.",
                    "IndexError": "Posição fora da lista.", "KeyError": "Chave que não existe."}.get(type(erro).__name__, "")
            texto = str(erro) if isinstance(erro, _Parar) else f"Deu erro: {type(erro).__name__}: {erro}. {dica}"
            return False, texto + info
        if esperado is not None and _limpo(saida) != _limpo(esperado):
            return False, f"Rodou, mas o resultado é diferente.\n\nEsperado:\n{esperado}\n\nO seu:\n{saida or '(nada foi mostrado: faltou print?)'}" + info
    if falta:
        return False, "O resultado bate, mas " + falta
    return True, "Funciona! Passou em todos os testes."

def _corrigir(n, codigo):
    ok, msg = _avaliar(n, codigo)
    _OK.add(n) if ok else _OK.discard(n)
    print(("✅ " if ok else "❌ ") + msg)
    print(f"\nPlacar: {len(_OK)}/{len(_EX)}")

def _prova(linhas):
    """Célula que começa com '# 1)' é corrigida em vez de rodar direto."""
    import re
    m = re.match(r"\s*#\s*(\d+)\)", linhas[0]) if linhas else None
    if not m or m.group(1) not in _EX:
        return linhas
    return [f"_corrigir({m.group(1)!r}, {''.join(linhas)!r})\n"]

def resposta(n):
    print(_EX[str(n)]["resposta"])

def iniciar(licao):
    _EX.clear()
    _EX.update(_TUDO[str(licao)])
    _OK.clear()
    filtros = get_ipython().input_transformers_cleanup
    filtros[:] = [f for f in filtros if getattr(f, "__name__", "") != "_prova"]
    filtros.append(_prova)
    print("Pronto! Responda as questões.")
