"""Valida o recorte congelado sem acessar serviços externos."""
import csv
import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def ler(nome):
    with (ROOT / 'dados' / (nome + '.csv')).open(encoding='utf8', newline='') as f:
        return list(csv.reader(f))[1:]


def conferir(condicao, detalhe):
    if not condicao:
        raise ValueError(detalhe)


pecas = ler('variacoes')
conferir(Counter(r[1] for r in pecas) == {'Brisa Paulista': 12, 'Passo Urbano': 12}, 'campanhas')
conferir(len({(r[1], r[6].lower().strip()) for r in pecas}) == 24, 'texto repetido')
for r in pecas:
    palavras, limite, segundos, duracao = map(int, r[8:12])
    conferir(len(r[6].split()) == palavras <= limite and 0 < segundos <= duracao
             and r[12] == 'APTA' and r[5] and r[7], r[0])
avaliacao = ler('avaliacao')
conferir(len(avaliacao) == len({a[0] for a in avaliacao}) == 10, 'amostra')
for a in avaliacao:
    conferir(any(p[0].startswith('T3-FINAL-' + a[0][0] + '-') and p[0].endswith(a[0][1:])
                 and p[1:3] == a[1:3] and p[5:8] == a[4:7] for p in pecas), a[0])
aprovadas = sum(a[7] == 'Aprovo sem reescrita' for a in avaliacao)
conferir(aprovadas == 9, 'aprovações')
grade = ler('conferencia')
conferir(len(grade) == 21 and all(r[2:6] == ['APTA','APROVADO','true','true'] for r in grade), 'grade')
testes = ler('testes')
conferir(len(testes) == 20 and all(r[2].startswith('PASSOU') for r in testes), 'testes')
arquivos = list((ROOT / 'workflows').glob('*.json'))
conferir(len(arquivos) == 5, 'arquivos')
total = 0
for f in arquivos:
    obj = json.loads(f.read_text(encoding='utf8'))
    nomes = {n['name'] for n in obj['nodes']}
    total += len(nomes)
    conferir(not obj['active'] and not obj.get('pinData') and len(nomes) == len(obj['nodes']), f.name)
    conferir(all('credentials' not in n and 'webhookId' not in n for n in obj['nodes']), f.name)
    for origem, tipos in obj['connections'].items():
        conferir(origem in nomes, origem)
        for portas in tipos.values():
            for porta in portas:
                for destino in porta or []:
                    conferir(destino['node'] in nomes, destino)
print(f'{total} nós em 5 fluxos | 24/24 formatos | {aprovadas}/10 sem reescrita | {len(grade)}/21 aprovações | {len(testes)} cenários documentados')
