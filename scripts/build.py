#!/usr/bin/env python3
"""Draws every image of the profile. Theme: Algerian zellige tiles. Edit the data, run again."""
import json, os, math, datetime, urllib.request
from pathlib import Path
from xml.sax.saxutils import escape

USER = "rafa-houssam"
OUT = Path(__file__).resolve().parent.parent / "assets"
THEMES = {
 "light": dict(bg="#F5F8FC", ink="#0B1F3A", dim="#53657F", line="#D5E0EE", blue="#1D5FD1", teal="#0E8F82", gold="#D9930D", empty="#E3EBF5"),
 "dark":  dict(bg="#0B1A30", ink="#EEF4FF", dim="#9DB0CC", line="#1F3557", blue="#5B93FF", teal="#2DD4BF", gold="#F5B942", empty="#152A49"),
}
SANS = "font-family:-apple-system,'Segoe UI',Helvetica,Arial,sans-serif"

def text(x, y, s, size, fill, weight=400, extra=""):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" font-weight="{weight}" {extra}>{escape(s)}</text>'

def star(cx, cy, r, fill, extra=""):
    """Eight-point zellige star."""
    pts = " ".join(f"{cx+(r if i%2==0 else r*.766)*math.cos(i*math.pi/8):.1f},{cy+(r if i%2==0 else r*.766)*math.sin(i*math.pi/8):.1f}" for i in range(16))
    return f'<polygon points="{pts}" fill="{fill}" {extra}/>'

def save(name, w, h, c, body, label, css=""):
    (OUT / name).write_text(
      f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{escape(label)}">'
      f'<style>text{{{SANS}}}{css}@media(prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>'
      f'<rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="18" fill="{c["bg"]}" stroke="{c["line"]}"/>{body}</svg>', encoding="utf-8")

def rosette(cx, cy, c, s=1):
    out = f'<g transform="translate({cx} {cy}) scale({s})">'
    for n, rad, size, col, spin in [(16,142,13,c["teal"],"a"), (8,98,27,c["blue"],"b"), (8,52,15,c["gold"],"a")]:
        out += f'<g class="{spin}">' + "".join(star(rad*math.cos(2*math.pi*i/n), rad*math.sin(2*math.pi*i/n), size, col) for i in range(n)) + '</g>'
    return out + f'<g class="b">{star(0,0,30,c["ink"])}{star(0,0,15,c["bg"])}</g></g>'

SPIN = ".a{animation:s 60s linear infinite}.b{animation:s 45s linear infinite reverse}@keyframes s{to{transform:rotate(360deg)}}"
LINES = ["I build apps powered by AI.", "I write neural networks from scratch.",
         "I turn models into full-stack AI systems.", "Always learning, growing, and always fighting."]
TYPE = ".l{opacity:0;animation:l 16s infinite}.l0{opacity:1}@keyframes l{0%{opacity:0}3%,22%{opacity:1}25%,100%{opacity:0}}"

def lines(x, y, size, c, anchor=""):
    return "".join(text(x, y, s, size, c["teal"], 600, f'class="l l{i}" style="animation-delay:{i*4}s" {anchor}') for i, s in enumerate(LINES))

def hero(t, c):
    alt = "Rafa Houssam, AI engineer building AI apps and systems, 3rd-year CS student at ESI Algiers."
    b = (text(56,98,"Salam, I’m",26,c["dim"]) + text(52,170,"Rafa Houssam",68,c["ink"],800,'letter-spacing="-2"')
         + text(56,214,"AI engineer building apps and systems with AI",21,c["ink"])
         + text(56,244,"3rd-year computer science student at ESI Algiers",18,c["dim"]) + lines(56,305,20,c) + rosette(840,190,c))
    save(f"hero-{t}.svg", 1040, 380, c, b, alt, SPIN+TYPE)
    mid = 'text-anchor="middle"'
    m = (rosette(210,150,c,.8) + text(210,315,"Rafa Houssam",44,c["ink"],800,mid)
         + text(210,350,"AI engineer",22,c["ink"],400,mid)
         + text(210,377,"CS student at ESI Algiers",17,c["dim"],400,mid) + lines(210,425,15,c,mid))
    save(f"hero-mobile-{t}.svg", 420, 460, c, m, alt, SPIN+TYPE)

PROJECTS = [  # file, repo, title, line 1, line 2, language, colour
 ("nn","NeuralNetworkFromScratch","Neural network from scratch","Opening the black box:","a network built by hand.","Jupyter","gold"),
 ("gpt","GPT-TRANSFORMER","GPT transformer","A transformer language model,","explored step by step.","Jupyter","blue"),
 ("aura","aura-vision-gsap-showcase","AURA Vision","A cinematic headset showcase","with GSAP scroll animations.","TypeScript","teal"),
 ("spam","email_spam_detection_NLP_classification_models","Email spam detection","NLP classification models","that catch spam emails.","Jupyter","teal"),
 ("uno","UNO_GAME-TP1_ALSDD-","UNO in the console","The card game, written in C","for data structures class.","C","gold"),
 ("fm","frontendMasters-projects","Frontend Masters projects","A collection of frontend","projects and exercises.","HTML","blue"),
]

def card(t, c, f, repo, title, l1, l2, lang, col):
    k = c[col]
    b = (f'<g transform="translate(428 58)"><g class="a">{star(0,0,32,k)}</g>{star(0,0,13,c["bg"])}</g>'
         + text(28,55,title,23,c["ink"],700) + text(28,96,l1,17,c["dim"]) + text(28,121,l2,17,c["dim"])
         + f'<circle cx="35" cy="162" r="7" fill="{k}"/>' + text(50,168,lang,15,c["ink"]))
    save(f"{f}-{t}.svg", 490, 196, c, b, f"{title}. {l1} {l2}", SPIN)

STACK = [("Interface","blue",["Next.js","JavaScript","HTML","CSS","Tailwind","Bootstrap","Figma"]),
         ("Server and data","teal",["Django","Python","PostgreSQL","MySQL","Docker","Git"]),
         ("Machine learning","gold",["TensorFlow","scikit-learn","NumPy","Pandas","MATLAB"])]

def stack(t, c):
    for suffix, W, per in (("",1040,7), ("-mobile",420,3)):
        y = 82; b = text(28,46,"What happens between a click and a prediction",23 if W>500 else 17,c["ink"],700); tops=[]
        cw = (W-84)/per
        for name, col, items in STACK:
            tops.append(y); b += star(36,y-6,9,c[col]) + text(54,y,name,18,c["ink"],700); y += 18
            for i, it in enumerate(items):
                x, yy = 56+(i%per)*cw, y+(i//per)*46
                b += f'<rect x="{x}" y="{yy}" width="{cw-10}" height="36" rx="8" fill="none" stroke="{c[col]}" stroke-width="1.5"/>' + text(x+(cw-10)/2,yy+23,it,14,c["ink"],500,'text-anchor="middle"')
            y += 46*math.ceil(len(items)/per) + 30
        b += f'<path d="M36 {tops[0]+8}V{y-36}" stroke="{c["line"]}" stroke-width="2"/><circle class="p" cx="36" cy="{tops[0]+8}" r="6" fill="{c["gold"]}"/>'
        css = f".p{{animation:p 4s ease-in-out infinite alternate}}@keyframes p{{to{{transform:translateY({y-44-tops[0]}px)}}}}"
        save(f"stack{suffix}-{t}.svg", W, int(y), c, b, "My stack. "+". ".join(f"{n}: {', '.join(i)}" for n,_,i in STACK), css)

def calendar():
    token = os.environ.get("GITHUB_TOKEN")
    if not token: return None
    q = '{user(login:"%s"){contributionsCollection{contributionCalendar{totalContributions weeks{contributionDays{contributionCount}}}}}}' % USER
    req = urllib.request.Request("https://api.github.com/graphql", json.dumps({"query":q}).encode(), {"Authorization":f"bearer {token}"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)["data"]["user"]["contributionsCollection"]["contributionCalendar"]

def mosaic(t, c, cal):
    """One star per day. Without data it shows a plain pattern and states no numbers."""
    if cal:
        weeks = [[d["contributionCount"] for d in w["contributionDays"]] for w in cal["weeks"]]
        title = f'{cal["totalContributions"]} contributions in the last year, one tile per day'
    else:
        weeks = [[0]*7 for _ in range(53)]; title = "My year in tiles (fills in after the first refresh)"
    top = max(1, max(max(w, default=0) for w in weeks)); b = text(28,46,title,21,c["ink"],700)
    for x, w in enumerate(weeks):
        for y, n in enumerate(w):
            lv = 0 if n == 0 else min(3, 1+int(3*n/top))
            col = [c["empty"], c["blue"], c["teal"], c["gold"]][lv]
            b += star(34+x*18.4, 84+y*18.4, 8.6, col, f'class="t" style="animation-delay:{(x+y)*.07:.2f}s"')
    save(f"mosaic-{t}.svg", 1040, 224, c, b, title, ".t{animation:w 7s ease-in-out infinite}@keyframes w{6%{opacity:.35}12%{opacity:1}}")

def button(t, c, f, label, col):
    save(f"{f}-{t}.svg", 170, 48, c, star(28,24,11,c[col]) + text(50,30,label,16,c["ink"],600), label)

if __name__ == "__main__":
    OUT.mkdir(exist_ok=True); cal = calendar()
    for t, c in THEMES.items():
        hero(t,c); stack(t,c); mosaic(t,c,cal)
        for p in PROJECTS: card(t,c,*p)
        for b in (("portfolio","Portfolio","blue"),("linkedin","LinkedIn","teal"),("github","All projects","gold")): button(t,c,*b)

    def pic(name, alt, width, mobile=False):
        s = ""
        if mobile:
            s += f'<source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/{name}-mobile-dark.svg"><source media="(max-width: 600px)" srcset="assets/{name}-mobile-light.svg">'
        return f'<picture>{s}<source media="(prefers-color-scheme: dark)" srcset="assets/{name}-dark.svg"><img src="assets/{name}-light.svg" alt="{escape(alt)}" width="{width}"></picture>'
    a = lambda url, inner: f'<a href="{url}">{inner}</a>'
    gh = f"https://github.com/{USER}"
    md = ['<div align="center">', "",
      "<p>"+pic("hero","Rafa Houssam, AI engineer, CS student at ESI Algiers","100%",True)+"</p>", "",
      "<p>"+a("https://rafa-houssam-professional.vercel.app/",pic("portfolio","Portfolio","170"))+" "
           +a("https://www.linkedin.com/in/rafa-houssam-5897312b2/",pic("linkedin","LinkedIn","170"))+" "
           +a(gh+"?tab=repositories",pic("github","All projects","170"))+"</p>", "",
      "<p>"+" ".join(a(f"{gh}/{p[1]}",pic(p[0],f"{p[2]}. {p[3]} {p[4]}","410")) for p in PROJECTS)+"</p>", "",
      "<p>"+pic("stack","My stack: interface, server and data, machine learning","100%",True)+"</p>", "",
      "<p>"+pic("mosaic","My GitHub contributions as a zellige mosaic","100%")+"</p>", "",
      "<p>Ask me about Next.js, Django, or turning a notebook model into a real API.</p>", "", "</div>", ""]
    (OUT.parent / "README.md").write_text("\n".join(md), encoding="utf-8")
