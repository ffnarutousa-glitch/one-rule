import yaml, json, sys
S = yaml.safe_load(open(sys.argv[1])); fps = int(sys.argv[2]); chunk = int(sys.argv[3]); only = sys.argv[4] if len(sys.argv) > 4 else ''
out = []
for s in S['shots']:
    if only and s['id'] not in only.split(','): continue
    n = max(1, round(s['dur'] * fps))
    for a in range(0, n, chunk): out.append({'shot': s['id'], 'f0': a, 'f1': min(n, a + chunk)})
print(json.dumps(out))
