"""Regenerates every SVG in assets/. Run: python tools/build_assets.py"""
import math, os, html
OUT = os.path.join(os.path.dirname(__file__), "..", "assets")
FONT = "'JetBrains Mono','SFMono-Regular',Consolas,'Liberation Mono',Menlo,monospace"
BG, GRID, INK, MUTED = "#0b1416", "#16292d", "#efe9dc", "#7f968f"
AMBER, TEAL, CORAL, SLATE = "#ffb454", "#4fd1c5", "#ff7a6b", "#8fa7b3"
RM = "@media (prefers-reduced-motion:reduce){*{animation:none!important}}"

def svg(w, h, body, style=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'font-family="{FONT}"><style>{style}{RM}</style>{body}</svg>')

def poly(pts):
    return "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts)

def grid(x, y, w, h, step=50, vsteps=None):
    s = ""
    for gx in range(0, w + 1, step):
        s += f'<line x1="{x+gx}" y1="{y}" x2="{x+gx}" y2="{y+h}"/>'
    for gy in range(0, h + 1, h // (vsteps or 2)):
        s += f'<line x1="{x}" y1="{y+gy}" x2="{x+w}" y2="{y+gy}"/>'
    return f'<g stroke="{GRID}" stroke-width="1">{s}</g>'

# ---------- header ----------
def header():
    W, H, MID, A = 1000, 300, 240, 26
    pts = []
    for x in range(0, W + 1, 2):
        t = min(max((x - 280) / 420, 0), 1); t = t * t * (3 - 2 * t)
        sq = math.tanh(3 * math.sin(2 * math.pi * x / 80))
        sn = math.sin(2 * math.pi * x / 150)
        pts.append((x, MID - A * ((1 - t) * sq + t * sn)))
    d = poly(pts)
    body = f'''
<defs>
 <linearGradient id="tail" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#fff"/></linearGradient>
 <mask id="sweep"><rect y="0" width="340" height="{H}" fill="url(#tail)"><animate attributeName="x" from="-340" to="1000" dur="5.5s" repeatCount="indefinite"/></rect></mask>
 <filter id="glow" x="-5%" y="-40%" width="110%" height="180%"><feGaussianBlur stdDeviation="3.2"/></filter>
</defs>
<rect width="{W}" height="{H}" rx="12" fill="{BG}"/>
{grid(0, 0, W, H, 50, 6)}
<text x="48" y="104" font-size="60" font-weight="700" fill="{INK}" letter-spacing="-1">dhia336</text>
<rect class="cur" x="296" y="58" width="5" height="52" fill="{AMBER}"/>
<text x="50" y="148" font-size="17" fill="{MUTED}">I build web apps, Android tools and the ESP32 gadgets they talk to.</text>
<text x="50" y="174" font-size="13" fill="{SLATE}" opacity=".7">bits on the left, pixels on the right</text>
<text x="952" y="34" font-size="12" fill="{MUTED}" opacity=".6" text-anchor="end">ch1  1v/div  5ms/div</text>
<path d="{d}" fill="none" stroke="{AMBER}" stroke-width="2" opacity=".28" stroke-linejoin="round"/>
<g mask="url(#sweep)">
 <path d="{d}" fill="none" stroke="{AMBER}" stroke-width="7" opacity=".55" filter="url(#glow)" stroke-linejoin="round"/>
 <path d="{d}" fill="none" stroke="#ffe2b0" stroke-width="2.2" stroke-linejoin="round"/>
</g>'''
    style = ".cur{animation:b 1.1s steps(1) infinite}@keyframes b{50%{opacity:0}}"
    return svg(W, H, body, style)

# ---------- icons (Simple Icons, CC0 paths; trademarks belong to their owners) ----------
import json
ICONS = json.load(open(os.path.join(os.path.dirname(__file__), "icons.json")))
ALIAS = {"BLE": "Bluetooth", "ESP32-CAM": "ESP32", "Cloudflare Workers": "Cloudflare", "Bootstrap 5": "Bootstrap"}

def icon(label, x, y, color, size=16):
    key = ALIAS.get(label, label)
    if key in ICONS:
        return f'<path transform="translate({x:.1f},{y:.1f}) scale({size/24:.4f})" fill="{color}" d="{ICONS[key]}"/>'
    return f'<rect x="{x+4:.1f}" y="{y+4:.1f}" width="8" height="8" fill="{color}"/>'

# ---------- stack marquee ----------
def stack():
    rows = [
        ([("Python", CORAL), ("FastAPI", CORAL), ("Node.js", CORAL), ("Express", CORAL), ("React", CORAL), ("Vite", CORAL),
          ("JavaScript", CORAL), ("HTML", CORAL), ("CSS", CORAL), ("PHP", CORAL), ("Supabase", CORAL), ("Cloudflare Workers", CORAL)], 44),
        ([("Kotlin", TEAL), ("Java", TEAL), ("Android", TEAL), ("Android Studio", TEAL), ("Gradle", TEAL), ("ESP32-CAM", AMBER),
          ("Arduino", AMBER), ("BLE", AMBER), ("C", AMBER), ("C++", AMBER), ("MySQL", SLATE), ("PostgreSQL", SLATE),
          ("MongoDB", SLATE), ("Git", SLATE), ("Linux", SLATE)], 54)]
    W, CW, GAP = 1000, 8.5, 44
    g, kf = "", ""
    for i, (items, dur) in enumerate(rows):
        y = 38 + i * 44
        widths = [24 + len(n) * CW + GAP for n, _ in items]
        Wset = sum(widths)
        copies = math.ceil(W / Wset) + 1
        parts, x = "", 0
        for _ in range(copies):
            for (n, c), w in zip(items, widths):
                parts += icon(n, x, y - 13, c) + f'<text x="{x+24:.0f}" y="{y}" font-size="14" fill="{INK}">{html.escape(n)}</text>'
                x += w
        g += f'<g class="{"a" if i == 0 else "b"}" style="animation-duration:{dur}s">{parts}</g>'
        kf += f"@keyframes {'a' if i == 0 else 'b'}{{{'to' if i == 0 else 'from'}{{transform:translateX({'-' if i == 0 else ''}{Wset:.0f}px)}}{'' if i == 0 else 'to{transform:none}'}}}"
    body = f'''
<defs>
 <linearGradient id="fade" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".12" stop-color="#fff"/><stop offset=".88" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
 <mask id="m"><rect width="{W}" height="100" fill="url(#fade)"/></mask>
</defs>
<rect width="{W}" height="100" rx="12" fill="{BG}"/>
<g mask="url(#m)">{g}</g>'''
    style = ".a,.b{animation:linear infinite}.a{animation-name:a}.b{animation-name:b}" + kf
    return svg(W, 100, body, style)

# ---------- divider ----------
def divider():
    W, H, M = 1000, 28, 14
    pts = [(0, M), (440, M), (452, M + 4), (462, M - 12), (472, M + 9), (482, M - 3), (492, M), (W, M)]
    d = poly(pts)
    body = f'''
<defs><filter id="g"><feGaussianBlur stdDeviation="2"/></filter></defs>
<path d="{d}" fill="none" stroke="{GRID}" stroke-width="2"/>
<path class="p" d="{d}" fill="none" stroke="{AMBER}" stroke-width="2" pathLength="100" stroke-dasharray="9 91"/>
<path class="p" d="{d}" fill="none" stroke="{AMBER}" stroke-width="5" opacity=".5" filter="url(#g)" pathLength="100" stroke-dasharray="9 91"/>'''
    style = ".p{animation:r 4s linear infinite}@keyframes r{from{stroke-dashoffset:9}to{stroke-dashoffset:-91}}"
    return svg(W, H, body, style)

# ---------- project channel rows ----------
def wave(kind):
    P, A = 150, 20
    def f(u):
        if kind == "ble":     # packet bursts
            return (1 if int(u * 24) % 2 == 0 else -1) if 0.35 < u < 0.7 else 0
        if kind == "ramp":    # timer ramp then reset
            return -1 + 2 * (u / 0.85) if u < 0.85 else -1
        if kind == "sine":    # layered sines
            return 0.65 * math.sin(2 * math.pi * u) + 0.3 * math.sin(6 * math.pi * u + 1)
        if kind == "spike":   # one capture per period
            return 1 if 0.48 < u < 0.54 else -0.15
        if kind == "steps":   # dashboard counters
            return -0.8 + 0.4 * min(int(u * 5), 4) if u < 0.9 else -0.8
        if kind == "pair":    # access + refresh token
            return 1 if 0.2 < u < 0.3 else (0.5 if 0.5 < u < 0.7 else -0.4)
        return 1 if u < 0.5 else -1      # square
    pts = []
    for i in range(3 * P + 12):
        u = (i % P) / P
        pts.append((i, 30 - A * f(u)))
    # keep vertical edges crisp for digital shapes
    return poly(pts)

PROJECTS = [
 # repo, title, description, extra line (flagship only), tags, colour, wave, seconds
 ("Mitrohelper", "MitroHelper", "Crowd-sourced live sightings for the Tunis metro, installable PWA in Arabic, French and English",
  "One Cloudflare Worker is the only Supabase writer: Turnstile CAPTCHA, rate limits, TOTP admin",
  ["Cloudflare Workers", "Supabase", "PostgreSQL", "JavaScript", "PWA"], CORAL, "pair", 5.4),
 ("esp32-cam-ble-remote", "ESP32-CAM BLE + WiFi Remote", "Android app for an ESP32-CAM: BLE control, WiFi live view, SD recording and browser", None,
  ["Java", "Android", "BLE", "ESP32-CAM", "Arduino"], AMBER, "ble", 4.2),
 ("EyeRule2020", "20-20-20", "Fullscreen break overlay over any app, adjustable timer, survives reboots", None,
  ["Kotlin", "Android", "Gradle"], TEAL, "ramp", 5.0),
 ("animation-portfolio", "Animation Portfolio", "Portfolio for a stick-figure animator, plain CSS motion, no animation libraries", None,
  ["React", "Vite", "CSS"], CORAL, "sine", 6.0),
]

def row(repo, title, desc, extra, tags, col, kind, dur):
    W, X, SW, SH = 1000, 668, 304, 60
    H = 118 if extra else 92
    Y = (H - SH) // 2
    ty, dy, ey, iy = (34, 56, 76, 90) if extra else (36, 58, None, 66)
    ex = f'<text x="30" y="{ey}" font-size="12.5" fill="{INK}" opacity=".78">{html.escape(extra)}</text>' if extra else ""
    ic, x = "", 30
    for t in tags:
        ic += icon(t, x, iy, col, 14) + f'<text x="{x+20}" y="{iy+11}" font-size="12" fill="{col}" opacity=".9">{html.escape(t)}</text>'
        x += 20 + len(t) * 7.3 + 20
    body = f'''
<defs>
 <clipPath id="c"><rect x="{X}" y="{Y}" width="{SW}" height="{SH}"/></clipPath>
 <filter id="g" x="-5%" y="-30%" width="110%" height="160%"><feGaussianBlur stdDeviation="2.4"/></filter>
</defs>
<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="8" fill="{BG}" stroke="{GRID}"/>
<rect x="0" y="14" width="{5 if extra else 4}" height="{H-28}" fill="{col}"/>
<text x="30" y="{ty}" font-size="18" font-weight="700" fill="{INK}">{html.escape(title)}</text>
<text x="30" y="{dy}" font-size="13" fill="{MUTED}">{html.escape(desc)}</text>
{ex}{ic}
<rect x="{X}" y="{Y}" width="{SW}" height="{SH}" rx="4" fill="#0e1c1f"/>
{grid(X, Y, SW, SH, 38, 2)}
<g clip-path="url(#c)"><g transform="translate({X},{Y})"><g class="w" style="animation-duration:{dur}s">
 <path d="{wave(kind)}" fill="none" stroke="{col}" stroke-width="5" opacity=".45" filter="url(#g)"/>
 <path d="{wave(kind)}" fill="none" stroke="{col}" stroke-width="1.8" stroke-linejoin="round"/>
</g></g></g>'''
    style = ".w{animation:s linear infinite}@keyframes s{to{transform:translateX(-150px)}}"
    return svg(W, H, body, style)

if __name__ == "__main__":
    import glob
    os.makedirs(os.path.join(OUT, "rows"), exist_ok=True)
    for old in glob.glob(os.path.join(OUT, "rows", "*.svg")):
        os.remove(old)
    out = {"header.svg": header(), "stack.svg": stack(), "divider.svg": divider()}
    for p in PROJECTS:
        out[f"rows/{p[0].lower()}.svg"] = row(*p)
    for name, content in out.items():
        with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
            f.write(content)
    print("wrote", len(out), "files")
