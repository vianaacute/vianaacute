#!/usr/bin/env python3
# Ubah teks di bawah lalu jalankan: python3 buat.py
import os
os.makedirs("assets", exist_ok=True)
H = 2500
o = []
add = o.append

def T(x, y, s, t, w="#8a2c62", extra=""):
    add(f'<text x="{x}" y="{y}" font-size="{s}" fill="{w}" {extra}>{t}</text>')

def hati(x, y, s, w="#ff4f9a", i=0):
    add(f'<g transform="translate({x} {y}) scale({s})"><path class="d" style="animation-delay:-{i*.3}s" fill="{w}" d="M0 11C-24 -5 -12 -24 0 -10C12 -24 24 -5 0 11Z"/></g>')

def kelinci(x, y, s=1, pita=True):
    add(f'<g transform="translate({x} {y}) scale({s})"><g class="a"><g fill="url(#bulu)" stroke="#e0559a" stroke-width="3">'
        '<ellipse cx="-21" cy="-55" rx="14" ry="36" transform="rotate(-13 -21 -55)"/><ellipse cx="21" cy="-55" rx="14" ry="36" transform="rotate(13 21 -55)"/><ellipse rx="50" ry="42"/></g>'
        '<g fill="#ffc2dc"><ellipse cx="-22" cy="-58" rx="6" ry="22" transform="rotate(-13 -22 -58)"/><ellipse cx="22" cy="-58" rx="6" ry="22" transform="rotate(13 22 -58)"/>'
        '<ellipse cx="-30" cy="10" rx="10" ry="6"/><ellipse cx="30" cy="10" rx="10" ry="6"/></g>'
        '<g fill="#4d1739"><circle cx="-17" cy="-4" r="6.5"/><circle cx="17" cy="-4" r="6.5"/></g><g fill="#fff"><circle cx="-15" cy="-7" r="2.5"/><circle cx="19" cy="-7" r="2.5"/></g>'
        '<path d="M-9 9q4.5 7 9 0q4.5 7 9 0" fill="none" stroke="#4d1739" stroke-width="3" stroke-linecap="round"/>'
        + ('<path d="M22 -34l24 -13v28l-24 -13l-20 13v-28z" fill="#ff4f9a" stroke="#fff" stroke-width="3" stroke-linejoin="round"/>' if pita else '') + '</g></g>')

def judul(y, t):
    add(f'<g filter="url(#bayang)"><rect x="180" y="{y}" width="440" height="66" rx="33" fill="url(#tombol)" stroke="#fff" stroke-width="4"/></g>')
    T(400, y+44, 30, t, "#fff")
    hati(218, y+36, .9, "#fff"); hati(582, y+36, .9, "#fff", 2)

def kartu(x, y, w, h, i=0, isi="#fff"):
    add(f'<g filter="url(#bayang)"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="30" fill="{isi}" fill-opacity=".92" stroke="#fff" stroke-width="4"/></g>')

def ombak(y, w, op, d):
    p = f"M0 {y}" + "q50 -34 100 0t100 0" + "t100 0" * 14 + "v70" + "q-50 34 -100 0t-100 0" + "t-100 0" * 14 + "z"
    add(f'<path class="g" style="animation-duration:{d}s" fill="{w}" opacity="{op}" d="{p}"/>')

# latar sunset menyambung dari atas sampai bawah
warna = [(0,"#4b2a8a"),(.1,"#a855c9"),(.18,"#ff7ab6"),(.25,"#ffc09a"),(.34,"#ffd3e6"),(.55,"#ffc4e1"),(.72,"#e9c6ff"),(.86,"#ff9cc8"),(1,"#7b3b9e")]
add('<defs><linearGradient id="s" x1="0" y1="0" x2="0" y2="1">' + "".join(f'<stop offset="{a}" stop-color="{c}"/>' for a,c in warna) + '</linearGradient>'
    '<linearGradient id="tombol" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#ff7ab6"/><stop offset="1" stop-color="#e83e8c"/></linearGradient>'
    '<radialGradient id="bulu" cy=".35"><stop offset=".6" stop-color="#fff"/><stop offset="1" stop-color="#ffe3f0"/></radialGradient>'
    '<radialGradient id="surya"><stop offset=".45" stop-color="#fff3b0"/><stop offset=".6" stop-color="#ffd27a"/><stop offset="1" stop-color="#ffd27a" stop-opacity="0"/></radialGradient>'
    '<filter id="bayang" x="-20%" y="-30%" width="140%" height="170%"><feDropShadow dy="6" stdDeviation="7" flood-color="#b02a70" flood-opacity=".3"/></filter></defs>')
add(f'<rect width="800" height="{H}" fill="url(#s)"/>')
for i in range(80):
    x, y = (i*211+37)%790, (i*317+23)%H
    add(f'<path class="k" style="animation-delay:-{i%7*.4}s" transform="translate({x} {y}) scale({.5+i%3*.3})" fill="#fff" d="M0 -10Q2 -2 10 0Q2 2 0 10Q-2 2 -10 0Q-2 -2 0 -10Z"/>')

# header
T(400, 115, 74, "Hai, aku Viana!", "#fff", 'filter="url(#bayang)"')
T(400, 168, 28, "selamat datang di dunia pink-ku", "#fff")
add('<circle class="d" cx="400" cy="380" r="210" fill="url(#surya)"/>')
kelinci(400, 345, 1.55)
for i,(x,y,s) in enumerate([(110,250,2),(690,230,1.6),(170,400,1.2),(650,390,1.4)]):
    hati(x, y, s, "#fff" if i%2 else "#ff4f9a", i)
ombak(455, "#fff", .35, 14); ombak(490, "#ffd9ea", .7, 9)

# tentang
judul(590, "Tentang aku")
for i,t in enumerate(["pecinta semua yang lucu-lucu","ikut nyumbang ide untuk bahasa Vue","suka bikin bot WA dan proyek kecil"]):
    y = 690+i*92
    kartu(90, y, 620, 72); hati(135, y+38, 1, i=i); T(420, y+46, 27, t)

# bahasa
judul(1000, "Yang aku kuasai")
for i,(t,c) in enumerate([("JavaScript","#ffe58f"),("Python","#c4e4ff"),("HTML","#ffc9a8")]):
    x = 60+i*240
    add(f'<g class="a" style="animation-delay:-{i}s">'); kartu(x, 1095, 200, 78, isi=c); T(x+100, 1145, 30, t); add('</g>')

# hobi
judul(1240, "Hobiku")
for i,(a,b,ik) in enumerate([("Bernyanyi","la la la~","♫"),("Jahilin","@rasyaatdia hehe","&gt;w&lt;"),("Travel","jalan-jalan terus","✈"),("Ngoding","sampai lupa waktu","&lt;/&gt;")]):
    x, y = 70+i%2*340, 1340+i//2*220
    add(f'<g class="a" style="animation-delay:-{i*.8}s">'); kartu(x, y, 320, 190)
    add(f'<circle cx="{x+160}" cy="{y+58}" r="40" fill="url(#tombol)"/>')
    T(x+160, y+71, 34, ik, "#fff"); T(x+160, y+136, 32, a); T(x+160, y+169, 21, b); add('</g>')

# training
judul(1820, "Ikut training model")
for i,(x,y,w,t) in enumerate([(200,1915,400,"VieCygni"),(55,2015,335,"VieNebula 320B"),(410,2015,335,"VieNebula 120B")]):
    add(f'<g class="a" style="animation-delay:-{i}s">'); kartu(x, y, w, 76, isi="#f3e8ff"); T(x+w/2, y+49, 28, t); add('</g>')

# tunangan
judul(2150, "Status: bertunangan")
kelinci(230, 2325, 1.1); kelinci(570, 2325, 1.1, False); hati(400, 2310, 4)
T(230, 2410, 30, "Viana", "#fff"); T(570, 2410, 30, "@rasyaatdia", "#fff")
T(400, 2465, 24, "makasih udah mampir", "#fff")

css = ("text{font-family:'Comic Sans MS','Trebuchet MS',sans-serif;font-weight:bold;text-anchor:middle}"
 ".a{animation:naik 4s ease-in-out infinite}.k{animation:kedip 2.6s infinite}.g{animation:geser 10s linear infinite}"
 ".d{animation:denyut 1.8s ease-in-out infinite;transform-box:fill-box;transform-origin:center}"
 "@keyframes naik{50%{transform:translateY(-8px)}}@keyframes kedip{50%{opacity:.15}}@keyframes geser{from{transform:translateX(-600px)}to{transform:translateX(-200px)}}"
 "@keyframes denyut{50%{transform:scale(1.1)}}@media (prefers-reduced-motion:reduce){*{animation:none!important}}")
with open("assets/viana-v2.svg","w",encoding="utf-8") as f:
    f.write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 {H}" width="1600" height="{H*2}"><style>{css}</style><clipPath id="c"><rect width="800" height="{H}" rx="40"/></clipPath><g clip-path="url(#c)">' + "".join(o) + '</g></svg>')
with open("README.md","w",encoding="utf-8") as f:
    f.write('<img src="assets/viana-v2.svg" width="100%" alt="Viana: JavaScript, Python, HTML. Hobi bernyanyi, jahilin @rasyaatdia, travel, ngoding. Ikut training VieCygni dan VieNebula 320B dan 120B. Bertunangan dengan @rasyaatdia.">\n')
