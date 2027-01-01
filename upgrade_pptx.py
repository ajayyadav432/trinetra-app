import collections.abc
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN

prs = Presentation()
prs.slide_width = Inches(13.33)
prs.slide_height = Inches(7.5)
blank_layout = prs.slide_layouts[6]

# Colors
RED = RGBColor(192, 0, 0)
DARK_BLUE = RGBColor(27, 75, 121)
GREEN = RGBColor(46, 125, 50)
GRAY_BG = RGBColor(235, 235, 235)
WHITE = RGBColor(255, 255, 255)
BLACK = RGBColor(0, 0, 0)
BANNER_RED = RGBColor(211, 47, 47)

def add_header(slide):
    # RAVERS Oval
    shape = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE, 
        Inches(0.5), Inches(0.2), Inches(1.8), Inches(0.5)
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = WHITE
    shape.line.color.rgb = BLACK
    tf = shape.text_frame
    tf.text = "RAVERS"
    tf.paragraphs[0].alignment = PP_ALIGN.CENTER
    tf.paragraphs[0].font.color.rgb = BLACK
    tf.paragraphs[0].font.bold = True
    tf.paragraphs[0].font.size = Pt(16)
    
    # SIH Logo
    try:
        slide.shapes.add_picture('sih_logo.png', Inches(10.8), Inches(0.1), height=Inches(0.8))
    except:
        pass

def add_text(slide, left, top, width, height, text, font_size=18, bold=False, color=BLACK, align=PP_ALIGN.LEFT):
    txBox = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(width), Inches(height))
    tf = txBox.text_frame
    tf.text = text
    p = tf.paragraphs[0]
    p.font.size = Pt(font_size)
    p.font.bold = bold
    p.font.color.rgb = color
    p.alignment = align
    return txBox, tf

# --- SLIDE 1 ---
slide = prs.slides.add_slide(blank_layout)
add_text(slide, 3.5, 0.5, 6, 1, "SMART INDIA HACKATHON 2025", 36, True, DARK_BLUE, PP_ALIGN.CENTER)
try:
    slide.shapes.add_picture('sih_logo.png', Inches(10.8), Inches(0.1), height=Inches(1.5))
except:
    pass

left_margin = 1.0
top_margin = 3.0
items = [
    ("Problem Statement ID – ", "SIH12345"),
    ("Problem Statement Title – ", "TRINETRA : Autonomous Dark Web Threat Intelligence & Actor Profiling"),
    ("Theme – ", "Cybersecurity / Defense"),
    ("PS Category – ", "Software"),
    ("Team ID – ", "57893"),
    ("Team Name – ", "RAVERS")
]

txBox = slide.shapes.add_textbox(Inches(left_margin), Inches(top_margin), Inches(8), Inches(4))
tf = txBox.text_frame
for label, val in items:
    p = tf.add_paragraph()
    p.text = label
    p.font.size = Pt(20)
    p.font.bold = True
    r = p.add_run()
    r.text = val
    if label == "Team Name – ":
        r.font.color.rgb = BLACK
        r.font.bold = True
    else:
        r.font.color.rgb = RED
        r.font.bold = True
    p.space_after = Pt(14)

# --- SLIDE 2 ---
slide = prs.slides.add_slide(blank_layout)
add_header(slide)
add_text(slide, 0, 0.5, 13.33, 0.8, "त्रिनेत्र - TRINETRA", 32, True, GREEN, PP_ALIGN.CENTER)

# Left Column - Problem
shape1 = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.5), Inches(1.5), Inches(5.5), Inches(2.2))
shape1.fill.solid(); shape1.fill.fore_color.rgb = GRAY_BG; shape1.line.fill.background()
tf1 = shape1.text_frame
p = tf1.paragraphs[0]
p.text = "Understanding The Problem"
p.font.bold = True
p.font.color.rgb = BLACK
p.font.size = Pt(18)
bullet_pts = [
    "Delayed Detection: Lack of automated monitoring leads to late identification.",
    "Fragmented Insights: Scattered PGP, Crypto wallets remain unconnected.",
    "Ineffective Attribution: Manual linking of cybercriminal personas is slow."
]
for pt in bullet_pts:
    p = tf1.add_paragraph()
    p.text = "• " + pt
    p.font.size = Pt(14)
    p.font.color.rgb = RED

# Left Column - Solution
shape2 = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.5), Inches(3.9), Inches(5.5), Inches(2.0))
shape2.fill.solid(); shape2.fill.fore_color.rgb = GRAY_BG; shape2.line.fill.background()
tf2 = shape2.text_frame
tf2.text = "Our Solution"
tf2.paragraphs[0].font.bold = True; tf2.paragraphs[0].font.color.rgb = BLACK
sol_pts = [
    "Autonomous Scanning: Continuous automated scheduler for Tor.",
    "Multimodal Fusion: Combines crypto wallets, PGP, and stylometry.",
    "Actionable Insights: Generates daily vulnerability reports."
]
for pt in sol_pts:
    p = tf2.add_paragraph(); p.text = "• " + pt; p.font.size = Pt(14); p.font.color.rgb = BLACK

# Right Column - USPs
shape3 = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.5), Inches(1.5), Inches(6.3), Inches(3.5))
shape3.fill.solid(); shape3.fill.fore_color.rgb = WHITE; shape3.line.color.rgb = BLACK
tf3 = shape3.text_frame
tf3.text = "Our Unique Solutions"
tf3.paragraphs[0].font.bold = True; tf3.paragraphs[0].font.color.rgb = BLACK
usp_pts = [
    "Dark Web Native: Specifically crafted for scanning volatile .onion sites.",
    "Lightweight Offline AI: Optimized to run locally ensuring no intel leaks.",
    "Advanced Stylometry: NLP author fingerprinting to link forum posts.",
    "Automated Persona Linking: Cross-references IDs to compute attribution (0-100)."
]
for pt in usp_pts:
    p = tf3.add_paragraph(); p.text = "• " + pt; p.font.size = Pt(16); p.font.color.rgb = BLACK

# Red Banner Footer
banner = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(6.6), Inches(13.33), Inches(0.9))
banner.fill.solid(); banner.fill.fore_color.rgb = BANNER_RED
banner.line.fill.background()
btf = banner.text_frame
btf.text = "75% OF THE PROTOTYPE IS ALREADY COMPLETED!!!"
btf.paragraphs[0].font.color.rgb = WHITE
btf.paragraphs[0].font.size = Pt(28)
btf.paragraphs[0].font.bold = True
btf.paragraphs[0].alignment = PP_ALIGN.CENTER

# --- SLIDE 3 ---
slide = prs.slides.add_slide(blank_layout)
add_header(slide)
add_text(slide, 1.0, 1.0, 5, 0.5, "Methodology", 24, True)
add_text(slide, 7.0, 1.0, 5, 0.5, "Technical Approach", 24, True)

# Methodology Text
txBox = slide.shapes.add_textbox(Inches(0.5), Inches(1.5), Inches(6.0), Inches(5))
tf = txBox.text_frame
m_pts = [
    "Multimodal Data Acquisition: Scrapes target HTML, server banners, SSL certificates.",
    "Feature Extraction: Parses high-value identifiers (Bitcoin/Monero/Ethereum, PGP).",
    "Stylometry Analysis: NLP on Corpus Posts to build linguistic fingerprints.",
    "Correlation Engine & Persona Fusion: Cross-references identifiers to generate graphs.",
    "Decision & Adaptive Response: Generates PDF reports and critical UI alerts."
]
for pt in m_pts:
    p = tf.add_paragraph(); p.text = "• " + pt; p.font.size = Pt(16); p.space_after = Pt(10)

# Flowchart
flow_labels = ["Job Scheduler (APScheduler)", "Scanner Engine (Tor / Direct)", "Extract Identifiers (PGP / Crypto)", "Stylometry & NLP Analysis", "Persona Fusion & Scoring (0-100)", "Admin Dashboard & PDF Export"]
top_y = 1.8
for idx, label in enumerate(flow_labels):
    s = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(7.5), Inches(top_y), Inches(4.5), Inches(0.5))
    s.fill.solid()
    s.fill.fore_color.rgb = WHITE if idx % 2 == 0 else RGBColor(232, 245, 233)
    s.line.color.rgb = BLACK
    p = s.text_frame.paragraphs[0]
    p.text = label
    p.font.size = Pt(14)
    p.font.bold = True
    p.font.color.rgb = BLACK
    p.alignment = PP_ALIGN.CENTER
    if idx < len(flow_labels) - 1:
        # Down arrow
        arr = slide.shapes.add_shape(MSO_SHAPE.DOWN_ARROW, Inches(9.65), Inches(top_y + 0.5), Inches(0.2), Inches(0.3))
        arr.fill.solid(); arr.fill.fore_color.rgb = BLACK
    top_y += 0.8

# --- SLIDE 4 ---
slide = prs.slides.add_slide(blank_layout)
add_header(slide)
add_text(slide, 0, 0.5, 13.33, 0.5, "IMPACT AND BENEFITS", 32, True, BLACK, PP_ALIGN.CENTER)

def add_outline_box(slide, left, top, width, height, title, pts):
    s = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(height))
    s.fill.solid(); s.fill.fore_color.rgb = WHITE; s.line.color.rgb = DARK_BLUE; s.line.width = Pt(2)
    tf = s.text_frame
    p = tf.paragraphs[0]
    p.text = title; p.font.bold = True; p.font.size = Pt(18); p.font.color.rgb = BLACK; p.space_after = Pt(10)
    for pt in pts:
        p = tf.add_paragraph(); p.text = "• " + pt; p.font.size = Pt(14); p.font.color.rgb = BLACK

add_outline_box(slide, 0.5, 1.5, 6, 2.5, "Potential Impact on Cyber Defense", ["Early Threat Detection – Identifies vulnerable assets.", "De-anonymization – Unmasks true identity.", "Task Readiness – Automates OSINT."])
add_outline_box(slide, 6.8, 1.5, 6, 2.5, "Mission & Operational Benefit", ["Risk Reduction – Continuous monitoring.", "Operational Safety – Works entirely offline.", "Crisis Handling – Escalates critical vulnerabilities."])
add_outline_box(slide, 0.5, 4.3, 12.3, 2.5, "Economic and Strategic Gains", ["Cost Savings – Automates hundreds of hours of manual labor.", "Resource Optimization – Runs efficiently on minimal hardware.", "Global Leadership – Proactive intelligence."])

# --- SLIDE 5 ---
slide = prs.slides.add_slide(blank_layout)
add_header(slide)
add_text(slide, 0, 0.5, 13.33, 0.5, "FEASIBILITY AND VIABILITY", 32, True, BLACK, PP_ALIGN.CENTER)

# Top Left
s1 = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.5), Inches(1.5), Inches(7.5), Inches(2.5))
s1.fill.solid(); s1.fill.fore_color.rgb = GRAY_BG; s1.line.color.rgb = BLACK
tf1 = s1.text_frame; tf1.paragraphs[0].text = "Analysis of feasibility:"; tf1.paragraphs[0].font.bold = True; tf1.paragraphs[0].font.size = Pt(18)
for pt in ["Proven Research Base (OSINT & Stylometry).", "Hardware Compatibility (Laptops/Edge).", "Scalability to PostgreSQL.", "Operational Reliability (24/7 autonomous)."]:
    tf1.add_paragraph().text = "• " + pt

# Bottom WHAT IFs
add_text(slide, 0.5, 4.2, 5, 0.5, "WHAT IFs....?", 24, True)
what_ifs = [("Tor Node Fails?", "Graceful retry", RGBColor(27, 75, 121)), ("Actors change handles?", "Multi-vector profile", RGBColor(230, 81, 0)), ("False positives?", "0-100 Scoring", RGBColor(46, 125, 50))]
left = 0.5
for q, a, col in what_ifs:
    sq = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(left), Inches(5.0), Inches(2.3), Inches(0.8))
    sq.fill.solid(); sq.fill.fore_color.rgb = col
    sq.text_frame.text = q
    sq.text_frame.paragraphs[0].font.color.rgb = WHITE
    sq.text_frame.paragraphs[0].alignment = PP_ALIGN.CENTER
    sq.text_frame.paragraphs[0].font.size = Pt(14)
    sa = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(left), Inches(5.8), Inches(2.3), Inches(1.2))
    sa.fill.solid(); sa.fill.fore_color.rgb = WHITE; sa.line.color.rgb = col
    sa.text_frame.text = a
    sa.text_frame.paragraphs[0].font.color.rgb = BLACK
    sa.text_frame.paragraphs[0].alignment = PP_ALIGN.CENTER
    sa.text_frame.paragraphs[0].font.size = Pt(12)
    left += 2.5

# Strategies Box
s2 = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(8.3), Inches(4.2), Inches(4.5), Inches(2.8))
s2.fill.solid(); s2.fill.fore_color.rgb = WHITE; s2.line.color.rgb = BLACK
tf2 = s2.text_frame; tf2.paragraphs[0].text = "Strategies to Overcome Challenges"; tf2.paragraphs[0].font.bold = True
tf2.add_paragraph().text = "• High volatility of Tor network: Use asynchronous scheduling."
tf2.add_paragraph().text = "• Unstructured forum data: Regex and BeautifulSoup parsing."

# --- SLIDE 6 ---
slide = prs.slides.add_slide(blank_layout)
add_header(slide)
add_text(slide, 0, 0.5, 13.33, 0.5, "RESEARCH & REFERENCES", 32, True, BLACK, PP_ALIGN.CENTER)

# Table
rows, cols = 4, 3
table = slide.shapes.add_table(rows, cols, Inches(0.5), Inches(1.5), Inches(8), Inches(3.5)).table
table.columns[0].width = Inches(1.5)
table.columns[1].width = Inches(3.25)
table.columns[2].width = Inches(3.25)

hdrs = ["Feature", "Our Solution (TRINETRA)", "Conventional"]
for c in range(cols):
    table.cell(0, c).text = hdrs[c]
    table.cell(0, c).fill.solid()
    table.cell(0, c).fill.fore_color.rgb = GREEN
    table.cell(0, c).text_frame.paragraphs[0].font.color.rgb = WHITE
    table.cell(0, c).text_frame.paragraphs[0].font.bold = True

data = [
    ("Methodology", "Multi-Vector Correlation (Crypto, PGP, Stylometry)", "Single-Modality (IP or Manual)"),
    ("Handling of Periodicity", "Proactive: Autonomous 24/7", "Reactive: Manual scripting"),
    ("Computational Cost", "Optimized for Edge/Offline SQLite", "Cloud Dependent")
]
for r in range(3):
    for c in range(3):
        table.cell(r+1, c).text = data[r][c]
        table.cell(r+1, c).text_frame.paragraphs[0].font.size = Pt(14)

# References
ref_box = slide.shapes.add_textbox(Inches(9.0), Inches(1.5), Inches(4.0), Inches(4.0))
tf = ref_box.text_frame
p = tf.paragraphs[0]; p.text = "Research References"; p.font.bold = True; p.font.size = Pt(20)
for r in ["Stylometry in Cybercrime Analysis", "Tor Network Scraping Best Practices", "OSINT Multi-Vector Tracking"]:
    tf.add_paragraph().text = "• " + r

prs.save('trinetra_presentation.pptx')
