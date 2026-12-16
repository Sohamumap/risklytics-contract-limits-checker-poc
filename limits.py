"""Read the insurance requirements out of a contract and compare them with the policies a
business actually holds, producing a clause-cited gap report."""
import re

COVERAGES = {
    "general liability": ["commercial general liability", "general liability", "cgl"],
    "auto liability": ["automobile liability", "auto liability", "business auto"],
    "workers comp": ["workers' compensation", "workers compensation"],
    "umbrella": ["umbrella", "excess liability"],
    "professional liability": ["professional liability", "errors and omissions", "e&o"],
    "cyber": ["cyber liability", "network security"],
}
MONEY = r"\$\s?([\d,.]+)\s*(million|m|k)?"
ENDORSE = {"additional insured": r"additional insured", "waiver of subrogation": r"waiver of subrogation",
           "primary and non-contributory": r"primary and non-?contributory"}


def to_amount(num, unit):
    v = float(num.replace(",", ""))
    return v * {"million": 1e6, "m": 1e6, "k": 1e3}.get((unit or "").lower(), 1)


def extract_requirements(contract):
    reqs, sentences = {}, re.split(r"(?<=[.;])\s+", contract)
    for idx, s in enumerate(sentences):
        low = s.lower()
        for cov, names in COVERAGES.items():
            if any(n in low for n in names):
                amounts = [to_amount(n, u) for n, u in re.findall(MONEY, s, re.I)]
                r = reqs.setdefault(cov, {"limit": 0, "endorsements": set(), "clause": idx + 1, "text": s.strip()})
                if amounts:
                    r["limit"] = max(r["limit"], max(amounts))
                for e, pat in ENDORSE.items():
                    if re.search(pat, low):
                        r["endorsements"].add(e)
    for s in sentences:  # contract-wide endorsements apply to all liability lines
        for e, pat in ENDORSE.items():
            if re.search(pat, s.lower()) and not any(n in s.lower() for ns in COVERAGES.values() for n in ns):
                for r in reqs.values():
                    r["endorsements"].add(e)
    return reqs


def gaps(reqs, policies):
    out = []
    for cov, r in reqs.items():
        p = policies.get(cov)
        if p is None:
            out.append({"coverage": cov, "issue": "no policy in force", "clause": r["clause"]}); continue
        if p["limit"] < r["limit"]:
            out.append({"coverage": cov, "issue": f"limit ${p['limit']:,.0f} below required ${r['limit']:,.0f}", "clause": r["clause"]})
        for e in sorted(r["endorsements"] - set(p.get("endorsements", []))):
            out.append({"coverage": cov, "issue": f"missing endorsement: {e}", "clause": r["clause"]})
    return out
