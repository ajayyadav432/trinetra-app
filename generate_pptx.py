import collections.abc
from pptx import Presentation
from pptx.util import Inches

prs = Presentation()

# Slide 1: Title
slide = prs.slides.add_slide(prs.slide_layouts[0])
title = slide.shapes.title
subtitle = slide.placeholders[1]
title.text = "SMART INDIA HACKATHON 2025\nTRINETRA: Autonomous Dark Web Threat Intelligence & Actor Profiling"
subtitle.text = "Problem Statement ID – SIH12345\nTheme – Cybersecurity / Defense\nPS Category – Software\nTeam ID – 57893\nTeam Name – RAVERS"

# Slide 2: Problem & Solution
slide = prs.slides.add_slide(prs.slide_layouts[1])
slide.shapes.title.text = "Understanding The Problem & Our Solution"
tf = slide.placeholders[1].text_frame
tf.text = "The Problem:"
p = tf.add_paragraph()
p.text = "- Delayed Detection: Lack of automated monitoring."
p.level = 1
p = tf.add_paragraph()
p.text = "- Fragmented Insights: Scattered PGP, Crypto wallets."
p.level = 1
p = tf.add_paragraph()
p.text = "- Ineffective Attribution: Manual linking is error-prone."
p.level = 1
p = tf.add_paragraph()
p.text = "Our Solution (TRINETRA):"
p.level = 0
p = tf.add_paragraph()
p.text = "- Autonomous Scanning: APScheduler for Tor."
p.level = 1
p = tf.add_paragraph()
p.text = "- Multimodal Fusion: Combines crypto, PGP, and stylometry."
p.level = 1
p = tf.add_paragraph()
p.text = "- Actionable Insights: Vulnerability reports & alerts."
p.level = 1

# Slide 3: Methodology
slide = prs.slides.add_slide(prs.slide_layouts[1])
slide.shapes.title.text = "Methodology & Technical Approach"
tf = slide.placeholders[1].text_frame
tf.text = "- Multimodal Data Acquisition: Scrapes via Tor."
tf.add_paragraph().text = "- Feature Extraction: Parses crypto, PGP, handles."
tf.add_paragraph().text = "- Stylometry Analysis: NLP linguistic fingerprints."
tf.add_paragraph().text = "- Correlation Engine: Persona Fusion Scoring (0-100)."
tf.add_paragraph().text = "- Tech Stack: Flask, SQLite, APScheduler, BeautifulSoup4."

# Slide 4: Impact
slide = prs.slides.add_slide(prs.slide_layouts[1])
slide.shapes.title.text = "Impact & Benefits"
tf = slide.placeholders[1].text_frame
tf.text = "Potential Impact on Cyber Defense:"
p = tf.add_paragraph()
p.text = "- Early Threat Detection before weaponization."
p.level = 1
p = tf.add_paragraph()
p.text = "- De-anonymization of cybercriminals."
p.level = 1
p = tf.add_paragraph()
p.text = "Mission & Operational Benefit:"
p.level = 0
p = tf.add_paragraph()
p.text = "- Risk Reduction via autonomous monitoring."
p.level = 1
p = tf.add_paragraph()
p.text = "- Operational Safety (100% Offline/On-premise)."
p.level = 1
p = tf.add_paragraph()
p.text = "Economic & Strategic Gains:"
p.level = 0
p = tf.add_paragraph()
p.text = "- Cost Savings via automation of manual OSINT."
p.level = 1

# Slide 5: Feasibility
slide = prs.slides.add_slide(prs.slide_layouts[1])
slide.shapes.title.text = "Feasibility & Viability"
tf = slide.placeholders[1].text_frame
tf.text = "Analysis of Feasibility:"
p = tf.add_paragraph()
p.text = "- Proven Research Base (OSINT & Stylometry)."
p.level = 1
p = tf.add_paragraph()
p.text = "- Hardware Compatibility (Runs on standard laptops)."
p.level = 1
p = tf.add_paragraph()
p.text = "WHAT IFs (Risk Mitigation):"
p.level = 0
p = tf.add_paragraph()
p.text = "- Tor Node Fails? Graceful downtime logging and auto-retry."
p.level = 1
p = tf.add_paragraph()
p.text = "- False Positives? Rigorous 0-100 Confidence Scoring."
p.level = 1
p = tf.add_paragraph()
p.text = "- Actors change handles? Multi-vector profiling maintains link."
p.level = 1

# Slide 6: References
slide = prs.slides.add_slide(prs.slide_layouts[1])
slide.shapes.title.text = "Research & References"
tf = slide.placeholders[1].text_frame
tf.text = "Competitive Advantage over Existing Solutions:"
p = tf.add_paragraph()
p.text = "- Multi-Vector Correlation vs Single-Modality."
p.level = 1
p = tf.add_paragraph()
p.text = "- Proactive (24/7 autonomous) vs Reactive (manual)."
p.level = 1
p = tf.add_paragraph()
p.text = "- Edge-optimized (Offline) vs Cloud-dependent."
p.level = 1
p = tf.add_paragraph()
p.text = "References:"
p.level = 0
p = tf.add_paragraph()
p.text = "- Stylometry in Cybercrime Analysis (IEEE)."
p.level = 1
p = tf.add_paragraph()
p.text = "- Tor Network Scraping Best Practices."
p.level = 1
p = tf.add_paragraph()
p.text = "- OSINT Multi-Vector Tracking."
p.level = 1

prs.save('trinetra_presentation.pptx')
