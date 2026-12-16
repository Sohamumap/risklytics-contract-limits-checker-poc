from limits import extract_requirements, gaps, to_amount

def test_amounts():
    assert to_amount("2", "million") == 2e6 and to_amount("1,000,000", None) == 1e6 and to_amount("500", "k") == 5e5

def test_extract():
    r = extract_requirements("General liability of $2M per occurrence. Umbrella of $5 million.")
    assert r["general liability"]["limit"] == 2e6 and r["umbrella"]["limit"] == 5e6

def test_global_endorsement():
    r = extract_requirements("General liability of $1M. All policies shall include waiver of subrogation.")
    assert "waiver of subrogation" in r["general liability"]["endorsements"]

def test_gaps():
    r = extract_requirements("General liability of $2M. Cyber liability of $1M.")
    g = gaps(r, {"general liability": {"limit": 1e6, "endorsements": []}})
    issues = {x["issue"] for x in g}
    assert "no policy in force" in issues and any("below required" in i for i in issues)
