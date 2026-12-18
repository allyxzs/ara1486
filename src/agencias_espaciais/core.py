"""ARA 1486 Space Agencies Atlas — core (standard library only)."""
REFERENCE_YEAR = 2026
WEIGHTS = {"crewed": 35, "launchers": 30, "probes": 20, "stations": 15}
DEMO_AGENCIES = [{'name': 'NASA', 'country': 'USA', 'founded': 1958, 'crewed': True, 'launchers': True, 'probes': True, 'stations': True}, {'name': 'ESA', 'country': 'Europe', 'founded': 1975, 'crewed': False, 'launchers': True, 'probes': True, 'stations': True}, {'name': 'ISRO', 'country': 'India', 'founded': 1969, 'crewed': False, 'launchers': True, 'probes': True, 'stations': False}, {'name': 'Roscosmos', 'country': 'Russia', 'founded': 1992, 'crewed': True, 'launchers': True, 'probes': True, 'stations': True}, {'name': 'CNSA', 'country': 'China', 'founded': 1993, 'crewed': True, 'launchers': True, 'probes': True, 'stations': True}, {'name': 'JAXA', 'country': 'Japan', 'founded': 2003, 'crewed': False, 'launchers': True, 'probes': True, 'stations': True}, {'name': 'AEB', 'country': 'Brazil', 'founded': 1994, 'crewed': False, 'launchers': False, 'probes': False, 'stations': False}, {'name': 'CSA', 'country': 'Canada', 'founded': 1989, 'crewed': False, 'launchers': False, 'probes': True, 'stations': True}]
def _tier(score):
    return "full-spectrum" if score >= 85 else "established" if score >= 40 else "emerging"
def analyze_agencies(data):
    arr = data if isinstance(data, list) else (data or {}).get("agencies")
    if not isinstance(arr, list) or not arr:
        raise ValueError("expected a non-empty array of agencies or {agencies:[...]}")
    agencies = []
    for i, raw in enumerate(arr):
        if not isinstance(raw, dict) or not raw.get("name") or not raw.get("country"):
            raise ValueError(f"agency {i}: name and country are required")
        founded = raw.get("founded")
        if not isinstance(founded, int) or not (1900 <= founded <= REFERENCE_YEAR):
            raise ValueError(f"agency {i}: founded must be a year 1900..{REFERENCE_YEAR}")
        flags = {k: bool(raw.get(k, False)) for k in WEIGHTS}
        score = sum(WEIGHTS[k] for k, v in flags.items() if v)
        agencies.append({"name": raw["name"], "country": raw["country"], "founded": founded,
                         "age": REFERENCE_YEAR - founded, "score": score, "tier": _tier(score), **flags})
    agencies.sort(key=lambda a: (-a["score"], a["founded"], a["name"]))
    oldest = min(agencies, key=lambda a: a["founded"])
    summary = {"count": len(agencies), "oldest": oldest["name"], "oldestFounded": oldest["founded"],
               "topScorer": agencies[0]["name"], "topScore": agencies[0]["score"],
               "crewedCapable": sum(1 for a in agencies if a["crewed"]),
               "countries": len({a["country"] for a in agencies})}
    items = [{"title": a["name"], "subtitle": f"{a['country']} · {a['founded']}", "metric": f"{a['score']}/100",
              "detail": f"age {a['age']}y in {REFERENCE_YEAR} · {a['tier']} · " +
                        (", ".join(k for k in WEIGHTS if a[k]) or "no capability flags")} for a in agencies]
    return {"summary": summary, "agencies": agencies, "items": items,
            "summaryText": f"{summary['count']} agencies · oldest: {oldest['name']} ({oldest['founded']}) · "
                           f"top capability: {agencies[0]['name']} ({agencies[0]['score']}/100) · "
                           f"crewed-capable: {summary['crewedCapable']}"}
def demo():
    return analyze_agencies(DEMO_AGENCIES)
def chart_svg():
    d = demo(); rows = []
    for i, a in enumerate(d["agencies"]):
        w = a["score"] * 6
        rows.append(f'<text x="20" y="{58 + i * 34}" fill="#e5e7eb" font-size="15" font-family="sans-serif">{a["name"]}</text>'
                    f'<rect x="220" y="{44 + i * 34}" width="{w}" height="18" rx="6" fill="#60a5fa"/>'
                    f'<text x="{232 + w}" y="{58 + i * 34}" fill="#67e8f9" font-size="14" font-family="sans-serif">{a["score"]}/100 · since {a["founded"]}</text>')
    h = 70 + len(d["agencies"]) * 34
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="980" height="{h}" viewBox="0 0 980 {h}">'
            f'<rect width="100%" height="100%" fill="#0b1220"/>'
            f'<text x="20" y="30" fill="#60a5fa" font-size="20" font-family="sans-serif">ARA 1486 · agency capability score</text>'
            + "\n".join(rows) + "</svg>\n")
