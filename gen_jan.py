# Gera o cronograma de janeiro/2027 e o código do nó "Selecionar post do dia".
# uso: python3 -I gen_jan.py legendas-janeiro.json day_shas.tsv reveillon_dez.json select_tail_jan.js cronograma-janeiro.json select_jan.js
import json, sys
C = {k: v['legenda'] for k, v in json.load(open(sys.argv[1])).items()}
shas = dict(l.split('\t')[:2] for l in open(sys.argv[2]).read().strip().split('\n'))
dez = json.load(open(sys.argv[3]))          # {"sha": {...}, "entries": [...]} -> o que ainda falta sair do repo de dezembro
S = []
def n(d, kind, k): return [f'{d}_{kind}.png'] if k == 1 else [f'{d}_{kind}_{i}.png' for i in range(1, k + 1)]
def story(d, k): S.append({'date': f'{d}/01/2027', 'slot': 'story', 'type': 'story', 'repo': 'jan', 'assets': n(d, 'story', k), 'caption': ''})
def feed(d, k): S.append({'date': f'{d}/01/2027', 'slot': 'feed', 'type': 'feed' if k == 1 else 'carousel', 'repo': 'jan', 'assets': n(d, 'feed', k), 'caption': C[d]})
def reel(d): S.append({'date': f'{d}/01/2027', 'slot': 'reels', 'type': 'reel', 'repo': 'jan', 'assets': [f'{d}_reel.mp4'], 'cover': f'{d}_capa.jpg', 'caption': C[d]})
for d, k in [('01',1),('02',1),('04',1),('05',1)]: story(d, k); feed(d, k)
reel('06'); reel('07')
for d, k in [('08',3),('09',4),('11',1),('12',1)]: story(d, k); feed(d, k)
story('13', 3)
for d, k in [('14',1),('15',2),('16',1),('18',1),('19',1)]: story(d, k); feed(d, k)
# 20/01 segurado (aguarda OK do Guilherme)
reel('21')
for d, k in [('22',4),('23',2),('25',6),('26',3),('27',3)]: story(d, k); feed(d, k)
# 28/01 cortado
story('29', 3); feed('29', 3)
reel('30')
for e in S:
    t = e['caption'].lower()
    assert 'seco' not in t and 'locker' not in t and 'atenção na edição' not in t and len(e['caption']) <= 2200 and t.count('#') <= 30, e['date']
    assert (e['type'] == 'story') == (e['caption'] == ''), e['date']
    for a in e['assets'] + ([e['cover']] if e.get('cover') else []): assert a[:2] == e['date'][:2] and a[:2] in shas, a
json.dump(S, open(sys.argv[5], 'w'), ensure_ascii=False, indent=1)
repos = {k: {'jsd': f'https://cdn.jsdelivr.net/gh/guilhermemarquesia/5asec-midia-{m}', 'pages': f'https://guilhermemarquesia.github.io/5asec-midia-{m}', 'sha': s}
         for k, m, s in [('dez', 'dezembro', dez['sha']), ('jan', 'janeiro', shas)]}
js  = '// Dois repositórios: cada post diz de qual vem ("repo"); o SHA do dia é procurado só dentro dele, então dia 31 de dezembro não colide com janeiro.\n'
js += '// Commit isolado por dia (branch dia-DD, < 50MB) -> evita o 403 "Package size exceeded 50 MB" do jsDelivr.\n'
js += '// Data com ANO: um post não volta a sair no mesmo dia do ano seguinte.\n'
js += 'const REPOS=' + json.dumps(repos) + ';\nconst SCHEDULE=' + json.dumps(dez['entries'] + S, ensure_ascii=False) + ';\n' + open(sys.argv[4]).read()
open(sys.argv[6], 'w').write(js); print(len(S), 'entradas de janeiro +', len(dez['entries']), 'de dezembro')
