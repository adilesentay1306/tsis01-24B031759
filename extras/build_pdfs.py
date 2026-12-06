import re,os,subprocess,csv,sys,glob,html
R=sys.argv[1]; os.chdir(R)
def md2html(md, res):
    p=subprocess.run(['pandoc','-f','markdown+pipe_tables-yaml_metadata_block','-t','html','--resource-path',res],input=md,capture_output=True,text=True,check=True)
    return p.stdout
CSS="""@page{size:A4;margin:18mm 16mm}body{font-family:'DejaVu Sans',Arial,sans-serif;font-size:10.5pt;line-height:1.45;color:#111}
h1{font-size:19pt;border-bottom:2px solid #111;padding-bottom:4px;margin-top:26px;page-break-before:always}h1.first{page-break-before:avoid}
h2{font-size:13.5pt;margin-top:18px}h3{font-size:11.5pt}table{border-collapse:collapse;width:100%;font-size:8.8pt;margin:8px 0}
td,th{border:1px solid #bbb;padding:3px 5px;vertical-align:top;word-break:break-word}th{background:#eee}
img{max-width:100%;max-height:230mm}pre{white-space:pre-wrap;word-break:break-word;background:#f6f6f6;padding:8px;font-size:8.6pt;border:1px solid #ddd}
code{font-size:9pt}.cover{text-align:center;margin-top:60mm}.cover h1{border:0;font-size:26pt;page-break-before:avoid}"""
def pdf(body,out,title):
    open('/tmp/_b.html','w',encoding='utf-8').write(f"<!doctype html><html><head><meta charset='utf-8'><title>{title}</title><style>{CSS}</style></head><body>{body}</body></html>")
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b=p.chromium.launch();pg=b.new_page();pg.goto('file:///tmp/_b.html');pg.pdf(path=out,format='A4',print_background=True,margin={'top':'16mm','bottom':'16mm','left':'14mm','right':'14mm'});b.close()
# ---- REPORT
def rd(p): return open(p,encoding='utf-8').read()
sub=rd('submission.json')
import json; j=json.loads(sub)
cover=f"<div class='cover'><h1>TSIS #01: Vibe-coded personal website</h1><p>Software Engineering</p><p><b>{j['full_name']}</b>, {j['student_id']}, group {j['group']}</p><p>Site: {j['site_url']}<br>Repository: {j['repo_url']}<br>Release tag: {j['release_tag']}<br>Vibe-coding platform: {j['vibe_platform']}</p></div>"
parts=[cover]
tr=list(csv.DictReader(open('docs/tests.csv',encoding='utf-8')))
req=list(csv.DictReader(open('docs/requirements.csv',encoding='utf-8')))
def esc(x): return html.escape(x)
# traceability
rows=''
for ac in [r for r in req if r['type']=='AC']:
    ts=[t for t in tr if t['ac_id']==ac['id']]
    us=ac['parent']; fr=[r['parent'] for r in req if r['id']==us]
    rows+=f"<tr><td>{fr[0] if fr else ''}</td><td>{us}</td><td>{ac['id']}</td><td>{esc(ac['text'])}</td><td>{', '.join(t['test_id'] for t in ts)}</td><td>{', '.join(t['result'] for t in ts)}</td></tr>"
trace="<h1>Requirements traceability</h1><table><tr><th>FR</th><th>US</th><th>AC</th><th>Acceptance criterion</th><th>Tests</th><th>Results</th></tr>"+rows+"</table>"
allt="<h2>All executed tests (docs/tests.csv)</h2><table><tr><th>ID</th><th>AC</th><th>Category</th><th>Actual</th><th>Result</th><th>Date</th></tr>"+''.join(f"<tr><td>{t['test_id']}</td><td>{t['ac_id']}</td><td>{t['category']}</td><td>{esc(t['actual'])}</td><td>{t['result']}</td><td>{t['date']}</td></tr>" for t in tr)+"</table>"
reqs="<h2>Requirements list (docs/requirements.csv)</h2><table><tr><th>ID</th><th>Type</th><th>Parent</th><th>Text</th><th>Priority</th><th>Iter.</th></tr>"+''.join(f"<tr><td>{r['id']}</td><td>{r['type']}</td><td>{r['parent']}</td><td>{esc(r['text'])}</td><td>{r['priority']}</td><td>{r['iteration']}</td></tr>" for r in req)+"</table>"
order=[('docs/01_requirements.md',reqs),('docs/02_content_privacy.md',''),('docs/03_design.md',''),('docs/04_testing.md',trace+allt),('docs/05_ai_review.md',''),('docs/06_deployment.md',''),('docs/07_reflection.md',''),('docs/08_checkpoints.md','')]
first=True
for f,extra in order:
    h=md2html(rd(f),'docs')
    h=h.replace('src="diagrams/','src="file://'+os.path.abspath('docs/diagrams')+'/').replace('src="evidence/','src="file://'+os.path.abspath('docs/evidence')+'/')
    parts.append(h+extra)
# evidence screenshots
shots=sorted(glob.glob('docs/evidence/*.png'))
parts.append("<h1>Evidence screenshots</h1>"+''.join(f"<h3>{os.path.basename(s)}</h3><img src='file://{os.path.abspath(s)}' style='max-height:120mm'>" for s in shots))
pdf(''.join(parts),'submission/01_Report.pdf','TSIS 01 Report')
# ---- AI EVIDENCE
ex=sorted(glob.glob('ai/exchange-*.md'))
b=[cover.replace('Vibe-coded personal website','AI evidence')]
summ="<h1 class='first'>Overview and evaluation</h1><table><tr><th>#</th><th>Stage</th><th>Tool / model</th><th>What was useful</th><th>What I had to correct</th></tr>"
for f in ex:
    t=rd(f); m=re.search(r'^---\n(.*?)\n---\n(.*)$',t,re.S); meta=dict(l.split(':',1) for l in m.group(1).split('\n') if ':' in l)
    def sec(n):
        mm=re.search(r'## '+n+r'\n(.*?)(?=\n## |\Z)',m.group(2),re.S); return mm.group(1).strip() if mm else ''
    summ+=f"<tr><td>{meta['id'].strip()}</td><td>{meta['stage'].strip()}</td><td>{meta['tool'].strip()}, {meta['model'].strip()}</td><td>{esc(sec('Output used'))[:300]}</td><td>{esc(sec('Problems found'))[:400]}</td></tr>"
summ+="</table><p>Exchanges 01, 02, 03 and 07 are copied unchanged from the chat history. Exchanges 04, 05 and 06 are the work of the agent in the final session and are recorded as the summaries it wrote; no separate prompt was typed for them (stated in each file). The agentic review decisions are in section 05 of the report.</p>"
b.append(summ)
for f in ex:
    t=rd(f); m=re.search(r'^---\n(.*?)\n---\n(.*)$',t,re.S)
    meta=dict(l.split(':',1) for l in m.group(1).split('\n') if ':' in l)
    h=f"<h1>Exchange {meta['id'].strip()}: {meta['stage'].strip()}</h1><p>Date {meta['date'].strip()} | {meta['tool'].strip()} | {meta['model'].strip()}</p>"
    h+=md2html(m.group(2).replace('## ','### '),'.')
    b.append(h)
pdf(''.join(b),'submission/03_AI_Evidence.pdf','TSIS 01 AI Evidence')
print('pdfs ok')
