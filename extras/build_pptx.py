import sys,os,json,csv
from pptx import Presentation
from pptx.util import Inches,Pt
from pptx.dml.color import RGBColor
R=sys.argv[1]; os.chdir(R)
j=json.load(open('submission.json',encoding='utf-8'))
tr=list(csv.DictReader(open('docs/tests.csv',encoding='utf-8')))
npass=sum(t['result']=='PASS' for t in tr)
P=Presentation(); P.slide_width=Inches(13.333); P.slide_height=Inches(7.5)
INK=RGBColor(17,17,17); ACC=RGBColor(26,53,255); MUT=RGBColor(90,90,90)
def tb(s,x,y,w,h,text,size=20,bold=False,color=INK):
    t=s.shapes.add_textbox(Inches(x),Inches(y),Inches(w),Inches(h)).text_frame; t.word_wrap=True
    lines=text if isinstance(text,list) else [text]
    for i,l in enumerate(lines):
        p=t.paragraphs[0] if i==0 else t.add_paragraph()
        p.text=l; p.font.size=Pt(size); p.font.bold=bold; p.font.color.rgb=color; p.space_after=Pt(8)
def slide(title,bullets=None,img=None,notes=''):
    s=P.slides.add_slide(P.slide_layouts[6])
    tb(s,0.7,0.45,12,1,title,34,True)
    ln=s.shapes.add_shape(1,Inches(0.7),Inches(1.35),Inches(1.2),Inches(0.06)); ln.fill.solid(); ln.fill.fore_color.rgb=ACC; ln.line.fill.background()
    wid=7.2 if img else 12
    if bullets: tb(s,0.7,1.7,wid,5.2,['• '+b for b in bullets],20)
    if img:
        from PIL import Image
        for f,x,w in img:
            iw,ih=Image.open(f).size; sc=min(4.6/iw,5.2/ih)
            s.shapes.add_picture(f,Inches(8.2),Inches(1.7),width=Inches(iw*sc),height=Inches(ih*sc))
    s.notes_slide.notes_text_frame.text=notes
    return s
s=P.slides.add_slide(P.slide_layouts[6])
tb(s,0.9,2.2,11.5,1.5,'Vibe-coded personal website',44,True)
tb(s,0.9,3.6,11.5,1,'Software Engineering, TSIS #01',24,False,MUT)
tb(s,0.9,4.5,11.5,1.5,[f"{j['full_name']}, {j['student_id']}, group {j['group']}",j['site_url']],20)
slide('Project and process',['Goal: a truthful personal site in Kazakh, Russian and English, on desktop and mobile',
 'One traceable chain: requirements, design, code, tests, review, deployment',
 'Built with an AI assistant (Claude), hosted free on InfinityFree over HTTPS',
 'Static HTML, CSS and JavaScript: no frameworks, no login, no external requests'])
slide('Development history',['1. Requirements, privacy rules and backlog written before any code (2 iterations)',
 '2. First prompt with facts and a dark "night" palette; first output saved as evidence',
 '3. Screenshot review found a defect (moon cut off); then I asked for a minimalist style',
 '4. Redesign: white page, one blue accent, thin lines; tests kept working',
 '5. Agentic review and 3 new tests; defects fixed; deployment and manual testing'])
slide('Key features',['Languages kk / ru / en on every page; <html lang>, title and description change too',
 'Pages: Home, Study (13 subjects, projects), Beyond class, Contact + privacy statement',
 'Language survives navigation, reload and blocked storage',
 'Mobile menu, skip link, alt text, contrast 6.9:1 or better, no horizontal scroll at 375 px',
 'No grades, student ID, phone or address published'],
 img=[('docs/evidence/design_minimal_home_desktop.png',8.2,4.8)])
slide('Architecture and design decisions',['Texts in one dictionary (i18n-data.js); HTML keeps English fallback',
 'D-01: one page per file with client-side translation (easy to maintain; English only without JavaScript)',
 'D-02: system fonts, no libraries or CDN (private and fast; looks different per OS)',
 'D-03: no login, no form (nothing to attack; contact by links)',
 'D-04: language in localStorage plus ?lang= in links'],
 img=[('docs/diagrams/component.png',8.4,4.5)])
slide('Testing and traceability',[f'{len(tr)} recorded tests, {npass} PASS; every acceptance criterion AC-01..AC-09 has a test',
 'Automated in Chromium (Playwright): languages, 375 px layout, links, privacy scan, no external requests',
 'Tests were checked by breaking the site on purpose',
 'Manual test with another person and tests on the hosted site (see report)',
 'tests.csv is generated from the result files, not typed by hand'])
slide('AI workflow and agentic review',['7 exchanges recorded: planning, implementation, refactoring, deployment, testing, debugging, review',
 'Review: 6 findings, 7 decisions: 3 accepted, 1 corrected, 3 rejected, each with a reason',
 'Accepted: language in links (T-17), CSP (T-18), focus after Escape (T-19)',
 'Corrected: "throw on missing key" became a console warning',
 'Rejected: full focus trap, i18n library, contact form (cost higher than value)'])
slide('Challenges',['Style change after the first output: structure and test markers made it cheap',
 'A test passed on unfixed code (T-19); I made it stricter so it could fail',
 'GitHub links cannot be checked from the agent sandbox (HTTP 403); checked on my computer',
 'Kazakh and Russian drafted with AI: need a native read',
 'Privacy: course list used only for names; no grades; photo without metadata'])
slide('Summary of the report',['Requirements: 10 FR, 7 NFR, 8 user stories, 9 acceptance criteria, 2 iterations',
 'Privacy and ethics: every detail classified public / private / omitted',
 'Design: sitemap, wireframes, sequence and component diagrams (Mermaid, PlantUML)',
 'Quality: tests, review, security notes (HTTPS, CSP, no secrets)',
 'Limitations: Chromium only, translations to be proofread, free hosting'])
slide('Launch and next step',[f"Site: {j['site_url']}",f"Repository: {j['repo_url']} (tag {j['release_tag']})",
 'Next: native proofreading of Kazakh text; test in Firefox and Safari'])
P.save('submission/05_presentation.pptx'); print('pptx ok')
