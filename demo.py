import json
from limits import extract_requirements, gaps
reqs = extract_requirements(open("data/contract.txt").read())
print("Requirements found in the contract:")
for c, r in reqs.items():
    print(f"  {c:20} ${r['limit']:>12,.0f}  {', '.join(sorted(r['endorsements'])) or '-'}   (sentence {r['clause']})")
g = gaps(reqs, json.load(open("data/policies.json")))
print(f"\n{len(g)} gap(s) before signing:")
for x in g:
    print(f"  [{x['coverage']}] {x['issue']}  (contract sentence {x['clause']})")
