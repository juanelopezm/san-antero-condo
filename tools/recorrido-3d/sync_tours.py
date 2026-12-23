"""Copies tours.json (stops of each apartment) into assets/js/recorrido.js."""
import json, os, re
here = os.path.dirname(os.path.abspath(__file__))
js = os.path.join(here, '../../assets/js/recorrido.js')
T = json.load(open(os.path.join(here, 'tours.json')))
s = open(js).read()
f = lambda x: json.dumps(x, ensure_ascii=False)
q = lambda t: "'" + t.replace("'", "\\'") + "'"
out = ''
for u, S in T.items():
    rows = [f"            [{f(a)}, {f(b)}, {f(c)}" + (f", {q(d)}, {q(e)}]" if d else ']') for a, b, c, d, e in S]
    out += ",\n        '" + u + "': { mode: 'walk', scene: '" + u + "', eye: 1.5, floor: 0, stops: [\n" + ',\n'.join(rows) + '] }'
a = s.index("'We are waiting for you here']] }") + len("'We are waiting for you here']] }")
b = s.index('\n    };', a)
open(js, 'w').write(s[:a] + out + s[b:])
