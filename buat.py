#!/usr/bin/env python3
# Ubah teks di bawah lalu jalankan: python3 buat.py
import os

os.makedirs("assets", exist_ok=True)
gambar = []
CSS = ("text{font-family:'Comic Sans MS','Trebuchet MS',sans-serif;text-anchor:middle;font-weight:bold}"
 ".a{animation:naik 4s ease-in-out infinite}.k{animation:kedip 2s infinite}.g{animation:geser 8s linear infinite}"
 ".d{animation:denyut 1.4s ease-in-out infinite;transform-box:fill-box;transform-origin:center}"
 "@keyframes naik{50%{transform:translateY(-9px)}}@keyframes kedip{50%{opacity:.2}}"
 "@keyframes geser{to{transform:translateX(-800px)}}@keyframes denyut{50%{transform:scale(1.15)}}"
 "@media (prefers-reduced-motion:reduce){*{animation:none!important}}")

def T(x, y, s, isi, warna="#8a2c62"):
    return f'<text x="{x}" y="{y}" font-size="{s}" fill="{warna}">{isi}</text>'

def hati(x, y, s, warna="#ff5fa2", i=0):
    return (f'<g transform="translate({x} {y}) scale({s})"><path class="d" style="animation-delay:-{i*.3}s" fill="{warna}" '
            'd="M0 10C-22 -6 -12 -22 0 -10C12 -22 22 -6 0 10Z"/></g>')

def kelinci(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><g class="a">'
      '<g fill="#fff" stroke="#e0559a" stroke-width="3"><ellipse cx="-20" cy="-55" rx="13" ry="34" transform="rotate(-12 -20 -55)"/>'
      '<ellipse cx="20" cy="-55" rx="13" ry="34" transform="rotate(12 20 -55)"/><ellipse rx="48" ry="40"/></g>'
      '<g fill="#5a1d44"><circle cx="-17" cy="-5" r="5"/><circle cx="17" cy="-5" r="5"/></g>'
      '<g fill="#ff9ac4"><ellipse cx="-29" cy="9" rx="9" ry="6"/><ellipse cx="29" cy="9" rx="9" ry="6"/></g>'
      '<path d="M-9 8q4.5 7 9 0q4.5 7 9 0" fill="none" stroke="#5a1d44" stroke-width="3"/></g></g>')

def awan(y, warna, kelas="g"):
    bulat = "".join(f'<circle cx="{i*80}" cy="{y}" r="52"/>' for i in range(21))
    return f'<g class="{kelas}" fill="{warna}">{bulat}<rect y="{y}" width="1600" height="200"/></g>'

def kartu(nama, alt, h, isi, latar="#ffe3f0", link=None):
    bintang = "".join(f'<circle class="k" style="animation-delay:-{i*.37}s" cx="{(i*173+30)%780}" cy="{(i*67+15)%(h-30)}" r="3" fill="#fff"/>' for i in range(16))
    with open(f"assets/{nama}.svg", "w", encoding="utf-8") as f:
        f.write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 {h}" width="800" height="{h}"><style>{CSS}</style>'
                f'<clipPath id="c"><rect width="800" height="{h}" rx="36"/></clipPath><g clip-path="url(#c)">'
                f'<rect width="800" height="{h}" fill="{latar}"/>{bintang}{isi}</g></svg>')
    img = f'<img src="assets/{nama}.svg" width="100%" alt="{alt}">'
    gambar.append(f'<a href="{link}">{img}</a>' if link else img)

def judul(teks):
    return ('<rect x="200" y="20" width="400" height="58" rx="29" fill="#ff5fa2"/>' + T(400, 60, 30, teks, "#fff")
            + hati(235, 50, 1, "#fff") + hati(565, 50, 1, "#fff", 2))

def pil(x, y, w, teks, warna, i=0):
    return (f'<g class="a" style="animation-delay:-{i*.7}s"><rect x="{x-w/2}" y="{y}" width="{w}" height="68" rx="34" fill="{warna}" stroke="#fff" stroke-width="5"/>'
            + T(x, y+44, 27, teks) + '</g>')

# 1. Header sunset
kartu("1-header", "Hai, aku Viana", 420,
  '<defs><linearGradient id="s" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#8e5bd9"/><stop offset=".55" stop-color="#ff7eb6"/><stop offset="1" stop-color="#ffc58f"/></linearGradient></defs>'
  '<rect width="800" height="420" fill="url(#s)"/><circle class="a" cx="400" cy="330" r="110" fill="#ffe08a"/>'
  + T(400, 105, 70, "Hai, aku Viana!", "#fff") + T(400, 155, 27, "selamat datang di dunia pink-ku", "#fff")
  + kelinci(400, 300, 1.2) + hati(120, 200, 2) + hati(690, 170, 1.6, "#fff", 2) + hati(640, 270, 1.2, i=3)
  + awan(400, "#ffb3d4") + awan(435, "#ffe3f0"))

# 2. Tentang
isi = judul("Tentang aku")
for i, t in enumerate(["pecinta semua yang lucu-lucu", "ikut nyumbang ide untuk bahasa Vue", "suka bikin bot WA dan proyek kecil"]):
    y = 105 + i*75
    isi += f'<rect x="60" y="{y}" width="540" height="60" rx="30" fill="#fff"/>' + hati(98, y+32, .9, i=i) + T(345, y+39, 24, t)
kartu("2-tentang", "Suka yang lucu, ikut ide bahasa Vue, suka bikin bot WA", 345, isi + kelinci(695, 245))

# 3. Bahasa
kartu("3-bahasa", "Menguasai JavaScript, Python, HTML", 220, judul("Yang aku kuasai")
  + pil(160, 112, 210, "JavaScript", "#ffe08a") + pil(400, 112, 210, "Python", "#bfe3ff", 1) + pil(640, 112, 210, "HTML", "#ffc7a8", 2), "#ffd1e6")

# 4. Proyek
isi = judul("Mainanku")
for i, (a, b) in enumerate([("Bot WA", "si tukang bales chat"), ("Bahasa Vue", "tim penyumbang ide"), ("Proyek mini", "kecil tapi gemes")]):
    x = 160 + i*240
    isi += (f'<g class="a" style="animation-delay:-{i}s"><rect x="{x-108}" y="105" width="216" height="155" rx="30" fill="#fff" stroke="#ff9ac4" stroke-width="5"/>'
            + hati(x, 150, 1.6, i=i) + T(x, 205, 27, a) + T(x, 238, 18, b) + '</g>')
kartu("4-proyek", "Bot WA, bahasa Vue, proyek mini", 290, isi)

# 5. Training
kartu("5-training", "Ikut training VieCygni dan VieNebula 320B dan 120B", 290, judul("Ikut training model")
  + pil(400, 100, 420, "VieCygni", "#e5d4ff") + pil(210, 190, 340, "VieNebula 320B", "#ffc2dd", 1) + pil(590, 190, 340, "VieNebula 120B", "#ffd9b8", 2), "#fff0f7")

# 6. Tunangan (paling bawah)
kartu("6-tunangan", "Bertunangan dengan @rasyaatdia", 380,
  judul("Status: bertunangan") + kelinci(215, 205) + kelinci(585, 205) + hati(400, 195, 3.5)
  + T(215, 290, 28, "Viana") + T(585, 290, 28, "@rasyaatdia")
  + awan(355, "#ff9ac4") + T(400, 362, 24, "makasih udah mampir", "#fff"),
  "#ffd1e6", "https://github.com/rasyaatdia")

with open("README.md", "w", encoding="utf-8") as f:
    f.write("\n".join(gambar) + "\n")
