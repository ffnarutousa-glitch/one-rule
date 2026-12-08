import yaml, json, sys
S = yaml.safe_load(open(sys.argv[1])); fps = int(sys.argv[2]); chunk = int(sys.argv[3]); only = sys.argv[4] if len(sys.argv) > 4 else ''
maxf = int(sys.argv[5]) if len(sys.argv) > 5 else 0
out = []
for s in S['shots']:
    if only and s['id'] not in only.split(','): continue
    n = max(1, round(s['dur'] * fps))
    if maxf < 0: out.append({'shot': s['id'], 'f0': n // 2, 'f1': n // 2 + 1}); continue
    if maxf: n = min(n, maxf)
    for a in range(0, n, chunk): out.append({'shot': s['id'], 'f0': a, 'f1': min(n, a + chunk)})
print(json.dumps(out))
