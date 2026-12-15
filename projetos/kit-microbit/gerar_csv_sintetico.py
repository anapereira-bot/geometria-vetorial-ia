"""Gera dados SIMULADOS para demonstração didática (GAAL, UNIFEI, 2026).
Não é uma coleta experimental, nem é o firmware do micro:bit.
Semente fixa; apenas biblioteca padrão do Python.
"""
import csv
import math
import random
from pathlib import Path

SEMENTE = 2026
COLUNAS = ['fase', 'codigo', 'repeticao', 'leitura', 'ax_mg', 'ay_mg', 'az_mg']
SAIDA = Path(__file__).with_name('PI2_840_leituras_SINTETICAS.csv')


def gerar():
    rng = random.Random(SEMENTE)
    direcoes = [(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)]
    blocos = [(0,c,r,v) for c,v in enumerate(direcoes,1) for r in range(1,6)]
    for par,(i,j) in enumerate([(0,1),(0,2),(1,2)]):
        for k,(s,t) in enumerate([(1,1),(1,-1),(-1,1),(-1,-1)]):
            v = [0.,0.,0.]
            v[i],v[j] = s/math.sqrt(2),t/math.sqrt(2)
            blocos.append((1,101+4*par+k,1,v))
    for fase,codigo,rep,v in blocos:
        # Pequena variação fixa por bloco + ruído por leitura; escolhas didáticas.
        centro = [1000*a + rng.gauss(0,25) for a in v]
        for leitura in range(1,21):
            a = [round(x+rng.gauss(0,18)) for x in centro]
            yield [fase,codigo,rep,leitura,*a]


def main():
    linhas = list(gerar())
    assert len(linhas)==840 and len({tuple(r[:4]) for r in linhas})==840
    with SAIDA.open('w',encoding='utf-8',newline='') as f:
        w = csv.writer(f)
        w.writerow(COLUNAS)
        w.writerows(linhas)
    print(f'{SAIDA}: {len(linhas)} linhas sintéticas (semente {SEMENTE}).')

if __name__ == '__main__':
    main()
