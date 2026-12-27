from dataclasses import asdict, fields
from pathlib import Path
import csv
import html
from .monitor import Sample

def write_csv(path, samples):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=[x.name for x in fields(Sample)])
        writer.writeheader()
        writer.writerows(asdict(x) for x in samples)

def write_html(path, samples):
    if not samples:
        raise ValueError("no samples")
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    s = samples[-1]
    esc = lambda value: html.escape("—" if value is None else str(value))
    demo = s.source == "demo"
    source = "OFFLINE DEMO" if demo else "DEVICE TELEMETRY"
    summary = ("Reconstructed snapshot and station frames; one captured ZTE response replayed. "
               "Repeated samples do not represent new RF observations." if demo else
               "Host-side diagnostic queries. These values do not establish RF reception or TX isolation.")
    cards = [
        ("Band class", s.band, "Reported by CDMA snapshot"),
        ("Nominal downlink", f"{s.nominal_rx_mhz:.2f} MHz" if s.nominal_rx_mhz is not None else None, "Calculated, not measured"),
        ("Channel", s.snapshot_channel, "CDMA snapshot"),
        ("Raw signal", s.signal_raw, "Vendor indicator • not dBm"),
    ]
    matches = sum(x.consistency == "match" for x in samples)
    errors = sum(bool(x.error) for x in samples)
    card_html = "".join(f'<article><label>{esc(k)}</label><strong>{esc(v)}</strong><small>{esc(n)}</small></article>' for k,v,n in cards)
    rows = "".join(f'<tr><td>{i}</td><td>{esc(x.timestamp)}</td><td>{esc(x.band)}</td><td>{esc(x.snapshot_channel)}</td><td>{esc(x.station_channel)}</td><td>{esc(x.zte_candidate)}</td><td>{esc(x.signal_raw)}</td><td class="{esc(x.consistency)}">{esc(x.consistency)}</td><td>{esc(x.error or "—")}</td></tr>' for i,x in enumerate(samples,1))
    document = f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Reversil RF Monitor v1.0</title><style>
*{{box-sizing:border-box}}body{{margin:0;background:#0b1018;color:#e8eef7;font:15px/1.55 system-ui,sans-serif}}main{{max-width:1220px;margin:auto;padding:38px 28px 64px}}header{{display:flex;align-items:center;justify-content:space-between;border-bottom:1px solid #273343;padding-bottom:22px;gap:16px;flex-wrap:wrap}}h1{{font-size:29px;line-height:1.2;margin:6px 0}}h2{{font-size:18px;margin:25px 0 12px}}.brand{{color:#56d8be;font-size:12px;letter-spacing:.15em;font-weight:750}}.badge{{border:1px solid #9d813c;color:#f6cf77;padding:6px 12px;border-radius:5px;font-size:12px;letter-spacing:.1em;font-weight:bold}}.notice{{border-left:3px solid #e9b85b;background:#201e1d;padding:12px 18px;margin:24px 0;color:#efd8ad}}.cards{{display:grid;grid-template-columns:repeat(4,1fr);gap:12px}}article,.panel{{background:#121c29;border:1px solid #29384a;border-radius:9px;padding:18px}}article label,small,.muted{{display:block;color:#a0afc3}}article strong{{display:block;font-size:clamp(22px,3vw,36px);font-weight:650;letter-spacing:-.04em;color:#f2f6fb;margin:6px 0}}small{{font-size:12px}}.stats{{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin:20px 0}}.stats b{{font-size:24px;color:#56d8be}}.stats span{{display:block;color:#a0afc3;font-size:13px}}.tablewrap{{overflow:auto;border:1px solid #29384a;border-radius:8px}}table{{border-collapse:collapse;width:100%;min-width:940px;font-size:13px;font-variant-numeric:tabular-nums}}th,td{{text-align:left;padding:12px;border-bottom:1px solid #29384a}}th{{background:#172433;color:#b6c6d8;white-space:nowrap}}td{{background:#101923}}.match{{color:#60debc}}.mismatch,.unavailable{{color:#f6cf77}}footer{{margin-top:26px;color:#a0afc3;font-size:13px}}button{{background:#1c3a3b;border:1px solid #3b776f;color:#a9f6e1;padding:8px 14px;border-radius:6px;cursor:pointer;font:inherit}}.sectionhead{{display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap}}@media(max-width:750px){{.cards{{grid-template-columns:repeat(2,1fr)}}main{{padding:20px 14px}}}}@media(max-width:360px){{.cards,.stats{{grid-template-columns:1fr}}}}
</style></head><body><main><header><div><div class="brand">REVERSIL / EMBEDDED SYSTEMS</div><h1>RF Monitor <small>v1.0.0 · ZTE AC2726 · QCDM</small></h1></div><div class="badge">{source}</div></header>
<div class="notice">{esc(summary)}</div><section class="cards">{card_html}</section>
<section class="stats"><div class="panel"><b>{len(samples)}</b><span>Samples processed</span></div><div class="panel"><b>{matches}/{len(samples)}</b><span>Snapshot / station agreement</span></div><div class="panel"><b>{errors}</b><span>Samples with query errors</span></div></section>
<div class="sectionhead"><h2>Diagnostic history</h2><button id="toggle" type="button">Show only non-matching / errors</button></div>
<div class="tablewrap"><table><thead><tr><th>#</th><th>UTC timestamp</th><th>Band</th><th>Snapshot</th><th>Station</th><th>ZTE candidate</th><th>Signal raw</th><th>Agreement</th><th>Errors</th></tr></thead><tbody>{rows}</tbody></table></div>
<p id="filterstatus" role="status" class="muted"></p>
<footer>Not a spectrum analyzer. No calibrated RSSI, IQ data, arbitrary frequency tuning or RF transmission isolation verified. The ZTE candidate field is correlation-only. Equipment and subscriber identifiers are excluded from exports.</footer>
<script>let filtered=false;const button=document.getElementById('toggle');button.addEventListener('click',()=>{{filtered=!filtered;let shown=0;for(const row of document.querySelectorAll('tbody tr')){{row.hidden=filtered&&row.cells[7].textContent==='match'&&row.cells[8].textContent==='—';if(!row.hidden)shown++}}button.textContent=filtered?'Show all samples':'Show only non-matching / errors';document.getElementById('filterstatus').textContent=shown+' samples shown';}});</script></main></body></html>"""
    path.write_text(document, encoding="utf-8")
