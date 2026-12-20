# Gera catalogo.js a partir dos dados abertos do MoveKit (CC BY 4.0): só o que o app usa, em português.
import json
e = json.load(open('dados/exercises.json', encoding='utf-8'))['exercises']
p = json.load(open('dados/pt-BR.json', encoding='utf-8'))
M, Q, D = p['muscles'], p['equipment'], p.get('difficulties', {})
out = []
for x in e:
    t = p['exercises'].get(x['slug'], {})
    out.append({'s': x['slug'], 'n': t.get('name') or x['name'], 'a': t.get('aliases') or [], 'd': t.get('description', ''),
                'm': [M.get(m, m) for m in x['primaryMuscles']], 'm2': [M.get(m, m) for m in (x.get('secondaryMuscles') or [])],
                'q': [Q.get(q, q) for q in x['equipment']], 'nv': D.get(x['difficulty'], x['difficulty']), 'met': x.get('met')})
js = ('// Dados de exercícios: MoveKit (https://movekit.com), CC BY 4.0. Gerado por gerar-catalogo.py.\n'
      'window.CATALOGO=' + json.dumps(out, ensure_ascii=False, separators=(',', ':')) + ';\n'
      'window.MUSCULOS=' + json.dumps(sorted(set(M.values())), ensure_ascii=False) + ';\n'
      'window.EQUIPAMENTOS=' + json.dumps(sorted(set(Q.values())), ensure_ascii=False) + ';\n')
open('catalogo.js', 'w', encoding='utf-8').write(js)
print(len(out), 'exercícios,', round(len(js.encode()) / 1024), 'KB;', 'níveis:', D)
