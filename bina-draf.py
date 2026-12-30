"""Bina draf.html untuk AddMaths - Start Now. Kandungan ialah teks HTML dan ikon SVG. Video hanya untuk section masalah (aset/m1 hingga m4, poster WebP).
Isi FORM_URL selepas form BCL dicipta, contoh: https://domain/embed/form/slug"""
import re
from html import escape as e
from pathlib import Path

FORM_URL = 'https://tuanpakya.com/embed/form/addmaths-start-now'  # form BCL 28322
WA = 'https://wa.me/message/G5YQCH4WSWKEL1'

P = {  # ikon garis 24x24
 'live': '<rect x="2.5" y="4" width="19" height="13" rx="2"/><path d="M8 21h8M12 17v4"/><circle cx="12" cy="9" r="2"/><path d="M8.5 14c.6-1.8 2-2.6 3.500-2.600s2.900.8 3.500 2.600"/>',
 'main': '<rect x="2.500" y="4.500" width="19" height="15" rx="3"/><path d="M10 9v6l5-3z" fill="currentColor"/>',
 'group': '<circle cx="12" cy="8" r="3"/><path d="M6.500 19c0-3.300 2.400-5.500 5.500-5.500s5.500 2.200 5.500 5.500"/><circle cx="4.800" cy="10" r="2"/><circle cx="19.200" cy="10" r="2"/><path d="M1.500 17c0-1.900 1-3.200 2.800-3.600M22.500 17c0-1.900-1-3.200-2.800-3.600"/>',
 'buku': '<path d="M12 6.500C10 5 6.500 4.500 3 5v13.500c3.500-.5 7 0 9 1.500 2-1.500 5.500-2 9-1.500V5c-3.500-.5-7 0-9 1.500zM12 6.500V20"/>',
 'naik': '<path d="M4 20v-5M10 20v-8M16 20V9M3 10l6-5 4 3 7-5M15.500 3H20v4.500"/>',
 'senarai': '<rect x="5" y="4" width="14" height="17" rx="2"/><path d="M9 4V2.500h6V4M8.500 10l1 1 2-2M8.500 15.500l1 1 2-2M14 10h2M14 15.500h2"/>',
 'sasar': '<circle cx="11" cy="13" r="8.500"/><circle cx="11" cy="13" r="4.500"/><path d="M11 13 21 3M17.500 3v3.500H21"/>',
 'piala': '<path d="M7 3h10v6a5 5 0 0 1-10 0zM7 5H3c0 4 1.500 6 4.500 6M17 5h4c0 4-1.500 6-4.500 6M12 14v4M8 21h8M9.500 18h5"/>',
 'jadual': '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 2.500V7M16 2.500V7M8 14h.01M12 14h.01M16 14h.01M8 17.500h.01M12 17.500h.01"/>',
 'zoom': '<rect x="2" y="6" width="13" height="12" rx="3"/><path d="m15 11 6.500-4v10L15 13"/>',
 'lori': '<path d="M2 6h12v11H2zM14 10h4l4 4v3h-8z"/><circle cx="7" cy="18" r="2" fill="#fff"/><circle cx="18" cy="18" r="2" fill="#fff"/>',
 'guru': '<path d="m12 3 10 4.500L12 12 2 7.500zM6 9.500V14c0 1.700 2.700 3.500 6 3.500s6-1.800 6-3.500V9.500M22 7.500V14"/>',
}
def ik(n): return f'<svg class="ik" viewBox="0 0 24 24" aria-hidden="true">{P[n]}</svg>'
def btn(t='Daftarkan anak saya'): return f'<div class="beli"><a class="btn" href="#daftar">{t}</a><p class="kecil"><b>RM35</b> sebulan</p></div>'
def kad(items, k='kad'): return f'<ul class="{k}">' + ''.join(f'<li>{ik(i)}<div><h3>{e(t)}</h3><p>{d}</p></div></li>' for i, t, d in items) + '</ul>'

graf = '<svg class="graf" viewBox="0 0 240 150" role="img" aria-label="Graf fungsi y = f(x)"><path class="paksi" d="M10 85h220M95 142V10M225 80l6 5-6 5M90 15l5-6 5 6"/><path class="lengkung" d="M28 135C55 5 100 5 128 85s62 60 88-50"/><text x="150" y="30">y = f(x)</text></svg>'

struktur = [
 ('Kelas Asas Bab', 'Dijalankan sebelum memasuki bab baru, bagi membaiki Asas Matematik yang diperlukan.', 'Ekstra kelas demi memastikan keberkesanan Kelas Utama.'),
 ('Kelas Utama', 'Kupasan mendalam bagi setiap topik.', 'Difokuskan sepenuhnya untuk sesi utama ini sahaja.'),
 ('Kelas Tutorial', 'Sesi pengukuhan intensif pelbagai aras soalan selepas setiap bab.', 'Satu lagi ekstra kelas demi mengukuhkan kefahaman.')]

U, T, S = 'Ulang kaji / latih tubi', 'Persediaan Trial SPM', 'Persediaan SPM sebenar'
pelan = [
 ('Tingkatan 4', 'Sep 2026 – Jan 2027', [
  ('Sep 2026', [('Bab 1: Fungsi', 'Functions'), ('Bab 2: Fungsi Kuadratik', 'Quadratic Functions')]),
  ('Okt 2026', [('Bab 3: Sistem Persamaan', 'Systems of Equations'), ('Bab 4: Indeks, Surd dan Logaritma', 'Indices, Surds and Logarithms')]),
  ('Nov 2026', [('Bab 5: Janjang', 'Progressions'), ('Bab 6: Hukum Linear', 'Linear Law')]),
  ('Dis 2026', [('Bab 7: Geometri Koordinat', 'Coordinate Geometry'), ('Bab 8: Vektor', 'Vectors')]),
  ('Jan 2027', [('Bab 9: Penyelesaian Segi Tiga', 'Solution of Triangles'), ('Bab 10: Nombor Indeks', 'Index Numbers')])]),
 ('Tingkatan 5', 'Feb – Mei 2027', [
  ('Feb 2027', [('Bab 1: Sukatan Membulat', 'Circular Measure'), ('Bab 2: Pembezaan', 'Differentiation')]),
  ('Mac 2027', [('Bab 3: Pengamiran', 'Integration'), ('Bab 4: Pilih Atur dan Gabungan', 'Permutation and Combination')]),
  ('Apr 2027', [('Bab 5: Taburan Kebarangkalian', 'Probability Distribution'), ('Bab 6: Fungsi Trigonometri', 'Trigonometric Functions')]),
  ('Mei 2027', [('Bab 7: Pengaturcaraan Linear', 'Linear Programming'), ('Bab 8: Kinematik Gerakan Linear', 'Kinematics of Linear Motion')])]),
 ('Ulang kaji dan SPM', 'Jun – Dis 2027', [
  ('Jun – Jul 2027', [(U, ''), (T, '')]), ('Ogos – Dis 2027', [(U, ''), (S, '')])])]
# Animasi latar kad: dua lakaran 140x72 setiap bulan, atas untuk bab pertama dan bawah untuk bab kedua.
# Kelas: dr = garis dilukis, jl = titik bergerak, nd = denyut, br = bar naik, pt = berpusing, ay = gelombang bergerak, is = kawasan terisi.
def dr(d, k=''): return f'<path class="dr {k}" pathLength="1" d="{d}"/>'
def jl(d, r=5): return f'<circle class="jl" r="{r}" style="offset-path:path(\'{d}\')"/>'
def nd(x, y, r=5): return f'<circle class="nd" cx="{x}" cy="{y}" r="{r}"/>'
paksi = '<path class="px" d="M4 66H136M20 70V4"/>'
def bar(xs): return ''.join(f'<rect class="br" x="{12+n*24}" y="{68-t}" width="15" height="{t}" style="animation-delay:{n*.18:.2f}s"/>' for n, t in enumerate(xs))
lakaran = {
 'Sep 2026': ('<rect class="px" x="6" y="8" width="38" height="56" rx="19"/><rect class="px" x="96" y="8" width="38" height="56" rx="19"/>' + dr('M26 24H110M102 18L110 24L102 30') + dr('M26 48H110M102 42L110 48L102 54', 'ox') + jl('M26 24H110', 4), paksi + dr('M30 6Q74 124 118 6') + jl('M30 6Q74 124 118 6')),
 'Okt 2026': (paksi + dr('M10 58L128 12') + dr('M14 10L126 62', 'ox') + nd(70, 35), paksi + dr('M26 68C30 30 60 18 134 12') + jl('M26 68C30 30 60 18 134 12')),
 'Nov 2026': (bar([12, 24, 36, 48, 60]), paksi + nd(36, 54, 4) + nd(58, 46, 4) + nd(80, 36, 4) + nd(104, 24, 4) + dr('M14 64L130 12', 'ox')),
 'Dis 2026': (paksi + dr('M36 54L112 16') + nd(36, 54) + nd(112, 16) + '<path class="px" stroke-dasharray="4 5" d="M36 54H112V16"/>', dr('M10 60L62 14M50 16L62 14L60 26') + dr('M62 14L130 40M118 41L130 40L123 30', 'ox') + dr('M10 60L130 40')),
 'Jan 2027': (dr('M10 66H130L92 8Z') + dr('M34 66A24 24 0 0 0 28 53', 'ox') + nd(92, 8, 4), bar([26, 34, 30, 46, 60])),
 'Feb 2027': ('<circle class="px" cx="70" cy="36" r="31"/><path d="M70 36H101"/><path class="pt ox" d="M70 36H101"/>' + nd(70, 36, 3), dr('M8 14C38 92 78 74 132 6') + '<g class="tg"><path class="ox" d="M-32 0H32"/><circle class="od" r="5"/></g>'),
 'Mac 2027': (paksi + '<path class="is" d="M34 66V46C56 8 84 12 116 34V66Z"/>' + dr('M24 60C52-4 86 8 132 46'), '<circle class="tk a" cx="30" cy="36" r="13"/><circle class="tk b" cx="70" cy="36" r="13"/><circle class="px" cx="110" cy="36" r="13"/>'),
 'Apr 2027': ('<path class="is" d="M46 66V44C54 24 60 10 70 10S86 24 94 44V66Z"/><path class="px" d="M4 66H136"/>' + dr('M6 64C44 64 48 10 70 10S96 64 134 64'), '<path class="px" d="M4 36H136"/><g clip-path="url(#kl)"><path class="ay" d="M-60 36C-50 4-40 4-30 36S-10 68 0 36S20 4 30 36S50 68 60 36S80 4 90 36S110 68 120 36S140 4 150 36S170 68 180 36"/></g>'),
 'Mei 2027': (paksi + '<path class="is" d="M20 66V26L62 38L98 66Z"/>' + dr('M12 24L132 58') + dr('M36 18L104 70', 'ox'), '<path class="px" d="M6 50H134M6 44V56M38 44V56M70 44V56M102 44V56M134 44V56"/>' + jl('M12 38H128', 9)),
 'Jun – Jul 2027': ('<path class="px" d="M50 16H130M50 40H130"/>' + dr('M12 16L20 24L34 8') + dr('M12 40L20 48L34 32', 'ox'), '<path class="px" d="M50 16H130M50 40H104"/>' + dr('M12 16L20 24L34 8') + dr('M12 40L20 48L34 32', 'ox')),
 'Ogos – Dis 2027': ('<circle class="px" cx="70" cy="36" r="31"/><path d="M70 36V20"/><path class="pt ox" d="M70 36H94"/>' + nd(70, 36, 3), dr('M20 58L92 14L106 34L34 72Z') + dr('M44 54L82 31M52 62L74 48', 'ox'))}
def seni(b):
    atas, bawah = lakaran[b]
    return f'<svg class="sn" viewBox="0 0 140 160" aria-hidden="true" focusable="false"><g>{atas}</g><g transform="translate(0 84)">{bawah}</g></svg>'
def bulan(b, xs): return f'<li class="bln"><div class="kd">{seni(b)}<h4>{b}</h4>' + ''.join(f'<p><b>{e(a)}</b>' + (f'<span lang="en">{e(c)}</span>' if c else '') + '</p>' for a, c in xs) + '</div></li>'
pelan_html = '<div class="tl"><svg width="0" height="0" style="position:absolute" aria-hidden="true"><clipPath id="kl"><path d="M4 0H136V72H4Z"/></clipPath></svg><div class="isi" aria-hidden="true"></div>' + ''.join(f'<div class="fh"><h3>{a}</h3><p>{b}</p></div><ol>{"".join(bulan(*x) for x in c)}</ol>' for a, b, c in pelan) + '</div>'

# Overlay header: kertas graf, lengkung dan formula AddMaths. Hiasan sahaja (aria-hidden).
def g(x, y, isi, k=1, putar=0): return f'<g transform="translate({x} {y}) rotate({putar}) scale({k})">{isi}</g>'
def fx(x, y, t, sz=26, putar=0): return f'<text x="{x}" y="{y}" font-size="{sz}" transform="rotate({putar} {x} {y})">{t}</text>'
parabola = '<path class="pk" d="M-130 0H130M0 130V-130"/><path d="M-92-118Q0 262 92-118"/><path class="ox" d="M-20 118L112-72"/><circle class="od" cx="50" cy="17" r="5"/>'
sinus = '<path class="pk" d="M-10 0H330M0 70V-70"/><path d="M0 0C26-76 54-76 80 0S134 76 160 0S214-76 240 0S294 76 320 0"/>'
segi = '<path d="M0 0H170L118-120Z"/><path class="ox" d="M30 0A30 30 0 0 0 21-21"/><text x="38" y="-10" font-size="20">θ</text><text x="78" y="26" font-size="20">c</text><text x="40" y="-68" font-size="20">b</text><text x="152" y="-60" font-size="20">a</text>'
vektor = '<path d="M0 0L120-70M104-73L120-70L112-56"/><path class="ox" d="M120-70L190 10M187-6L190 10L174 5"/><path class="pk" stroke-dasharray="6 7" d="M0 0L190 10"/>'
kuad = '<text font-size="27" y="0">x =</text><path d="M48-9H232"/><text font-size="24" x="56" y="-18">−b ± √(b² − 4ac)</text><text font-size="24" x="126" y="18">2a</text>'
dydx = '<text font-size="27" x="0" y="-10">dy</text><path d="M-2-2H36"/><text font-size="27" x="0" y="24">dx</text>'
def latar(kelas, w, h, isi, id): return f'<svg class="lt {kelas}" viewBox="0 0 {w} {h}" preserveAspectRatio="xMidYMin slice" aria-hidden="true" focusable="false"><defs><pattern id="{id}" width="40" height="40" patternUnits="userSpaceOnUse"><path class="kt" d="M40 0H0V40"/></pattern></defs><rect class="kp" width="{w}" height="{h}" fill="url(#{id})"/>{isi}</svg>'
hero_latar = latar('lt-d', 1440, 1004, g(1345, 250, parabola, .72) + g(440, 96, sinus, .8) + g(20, 800, segi, .72) + g(500, 980, vektor, .55) + g(1150, 962, kuad, .95) + g(70, 120, dydx, 1.1)
  + fx(180, 104, 'f(x) = ax² + bx + c', 25) + fx(1300, 90, '∫ xⁿ dx', 30, -5) + fx(180, 966, 'a² = b² + c² − 2bc kos A', 23) + fx(50, 480, 'logₐ x', 28, -8) + fx(800, 966, 'Tₙ = arⁿ⁻¹', 26, 4) + fx(1335, 560, 'ⁿCᵣ', 32, 8), 'kg1') \
  + latar('lt-m', 390, 1315, g(326, 100, parabola, .5) + fx(20, 38, 'f(x) = ax² + bx + c', 17) + fx(290, 482, '∫ xⁿ dx', 21, -6) + fx(20, 1294, 'a² = b² + c² − 2bc kos A', 16) + fx(290, 1294, 'Tₙ = arⁿ⁻¹', 17), 'kg2')

# Header hidup: teks formula ditaip huruf demi huruf, garisan dilukis, tahan, padam, ulang setiap 14 saat.
def hidupkan(svg):
    kira = [0]
    def mula(): kira[0] += 1; return (kira[0] * 1.3) % 6.5
    def teks(m):
        t0 = mula()
        return m[1] + ''.join(f'<tspan class="hf" style="animation-delay:{t0 + n*.11:.2f}s">{c}</tspan>' if c != ' ' else ' ' for n, c in enumerate(m[2])) + '</text>'
    def garis(m):
        if 'class="kt"' in m[0] or 'dasharray' in m[0]: return m[0]
        k = re.search(r'class="(\w+)"', m[0]); isi = re.sub(r' ?class="\w+"', '', m[0][5:-2])
        return f'<path class="lk {k[1] if k else ""}" pathLength="1" style="animation-delay:{mula():.2f}s"{isi if isi.startswith(" ") else " " + isi}/>'
    svg = re.sub(r'(<text[^>]*>)([^<]*)</text>', teks, svg)
    return re.sub(r'<path[^>]*/>', garis, svg)
hero_latar = hidupkan(hero_latar)

# TESTIMONI: semua di bawah ialah CONTOH rekaan untuk susun atur, bukan pelajar sebenar.
# Ganti dengan mesej sebenar (dengan izin pengirim), kemudian tukar True kepada False pada baris itu.
# Untuk guna screenshot sebenar: isi GAMBAR, contoh {'Aina Sofea': 'aset/testi-01.webp'}.
# Selagi ada satu True, label Contoh dan nota DRAF tersembunyi kekal, dan bina-live.py enggan membina versi live.
GAMBAR = {}
testi = [  # nama, siapa, mesej, balasan, masa, contoh?
 ('Puan Rohana', 'Ibu pelajar', ['Assalamualaikum cikgu. Buku modul dah sampai petang tadi', 'Kemas, anak saya terus buka bab 1'], 'Waalaikumussalam puan. Terima kasih maklumkan', '6:02 PM', True),
 ('Encik Faizal', 'Bapa pelajar', ['Cikgu, anak saya sekarang berani tanya soalan masa kelas', 'Dulu senyap je'], '', '9:55 PM', True),
 ('Puan Salina', 'Ibu pelajar', ['RM35 sebulan memang ringan untuk kami', 'Anak pun belajar dari rumah, tak perlu hantar ambil'], 'Terima kasih puan atas kepercayaan', '1:38 PM', True),
 ('Aina Sofea', 'Pelajar Tingkatan 4', ['Cikgu, saya dah tengok rakaman bab Fungsi 2 kali 😅', 'Baru faham kenapa kena cari domain dulu'], 'Bagus Aina. Cuba latihan dalam modul pula ya', '9:14 PM', True),
 ('Puan Mages', 'Ibu pelajar', ['Cikgu, jadual kelas senang nak ikut', 'Setiap Isnin dan Selasa anak dah tahu masa dia'], 'Bagus rutin macam tu puan', '5:26 PM', True),
 ('Encik Azman', 'Bapa pelajar asrama', ['Anak saya di asrama, tak sempat masuk live', 'Hujung minggu dia tengok rakaman. Lega ada pilihan macam ni'], '', '10:31 AM', True),
 ('Mrs Lim', 'Ibu pelajar DLP', ['Cikgu, the key terms list really helps my son', 'Dia boleh ikut kelas dalam BM dan English'], 'Glad it helps, Mrs Lim!', '8:47 PM', True),
 ('Danish Hakimi', 'Pelajar Tingkatan 4', ['Cikgu buat step satu-satu', 'Janjang yang saya selalu skip tu sekarang boleh buat sendiri'], '', '8:05 PM', True),
 ('Puan Norhayati', 'Ibu pelajar', ['Saya sendiri dah lupa AddMaths cikgu 😂', 'Sekarang bila anak stuck, dia tanya terus dalam group'], 'Itu gunanya group tu puan 👍', '10:12 PM', True),
 ('Encik Rahman', 'Bapa pelajar', ['Kelas asas bab tu bagus cikgu', 'Algebra anak saya memang lemah, jadi dia tak rasa tertinggal'], '', '7:20 PM', True),
 ('Kavitha', 'Pelajar Tingkatan 4', ['Modul tu ada contoh dulu baru latihan', 'Jadi bila stuck saya patah balik tengok contoh'], '', '11:03 AM', True),
 ('Puan Zuraidah', 'Ibu pelajar', ['Cikgu, tadi saya duduk sekali tengok kelas live', 'Suka cara cikgu tunggu pelajar jawab dulu'], 'Terima kasih puan, jemput tengok lagi', '6:41 PM', True)]
ada_contoh = any(t[5] for t in testi)
def kad_testi(n, siapa, msj, balas, masa, contoh):
    tag = '<span class="ctg">Contoh</span>' if contoh else ''
    if n in GAMBAR: return f'<li class="wa-k">{tag}<img src="{GAMBAR[n]}" alt="Testimoni WhatsApp daripada {e(n)}" loading="lazy"></li>'
    b = ''.join(f'<p>{e(m)}<small>{masa}</small></p>' for m in msj) + (f'<p class="b">{e(balas)}<small>{masa}</small></p>' if balas else '')
    return f'<li class="wa-k">{tag}<div class="wa-h"><span aria-hidden="true">{e(n.replace("Puan ", "").replace("Encik ", "").replace("Mrs ", "")[0])}</span><div><h3>{e(n)}</h3><small>{siapa}</small></div></div><div class="wa-b">{b}</div></li>'
# ---- CIKGU: edit di sini. Semua butiran di bawah ialah CONTOH.
# Bila sudah diganti dengan maklumat sebenar, tukar 'contoh' kepada False (tag dan sekatan live hilang).
cikgu = {
  'contoh': True,
  'nama': 'Cikgu Fahmi',
  'jawatan': 'Guru Matematik Tambahan',
  'angka': [('14 tahun', 'mengajar AddMaths'), ('2,000+', 'pelajar dibimbing')],
  'cerita': [
    '<b>Masa Tingkatan 4, saya sendiri gagal AddMaths.</b> Bukan sebab malas. Saya tertinggal bab Fungsi, malu nak bertanya, dan lepas tu semua bab rasa macam bahasa asing.',
    'Seorang guru suruh saya berhenti kejar silibus dan mula semula dari bab pertama. Perlahan-lahan, soalan yang dulu saya langkau mula masuk akal.',
    'Sebab itu saya jadi guru. Bila anak anda kata "saya tak faham", saya tahu perasaan itu, dan saya tahu dari mana dia perlu mula.'],
  'sejarah': [
    ('2012', 'Ijazah Sarjana Muda Pendidikan (Matematik)', 'Mula mengajar AddMaths di sekolah menengah.'),
    ('2017', 'Sarjana Pendidikan (Matematik)', 'Mengkaji cara membantu pelajar yang lemah asas.'),
    ('2020', 'Mula mengajar secara online', 'Kelas live untuk pelajar dari seluruh Malaysia.'),
    ('2026', 'AddMaths – Start Now', 'Program yang bermula semula dari Bab 1.')],
}
cikgu_html = (('<!-- DRAF: maklumat cikgu masih contoh. -->' if cikgu['contoh'] else '')
  + '<section class="n2"><div class="w dua cikgu"><div class="ck-g"><img src="aset/cikgu-fahmi.webp" alt="' + cikgu['nama'] + ', ' + cikgu['jawatan'] + '" width="891" height="1200" loading="lazy"></div><div>'
  + '<h2>Kenali <span class="or">' + cikgu['nama'] + '</span></h2><p class="ck-j">' + cikgu['jawatan'] + (' <span class="ck-t">Contoh</span>' if cikgu['contoh'] else '') + '</p>'
  + '<div class="ck-c">' + ''.join(f'<p>{p}</p>' for p in cikgu['cerita']) + '</div>'
  + '<dl class="ck-a">' + ''.join(f'<div><dt>{b}</dt><dd>{a}</dd></div>' for a, b in cikgu['angka']) + '</dl></div>'
  + '<ol class="ck-s">' + ''.join(f'<li><b>{t}</b><h3>{h}</h3><p>{p}</p></li>' for t, h, p in cikgu['sejarah']) + '</ol></div></section>')

# ---- STIKER: (fail dalam aset/, keterangan, bentuk). l = landskap, k = petak, p = portrait
stiker = [
  [('cikgu-mengajar','Cikgu Fahmi mengajar Fungsi Kuadratik di hadapan kelas','l'),('st-selfie1','Pelajar selfie dengan buku modul','p'),('cikgu-ramai','Cikgu Fahmi bergambar dengan pelajar yang mengangkat buku modul','l')],
  [('st-study1','Pelajar belajar di rumah dengan buku modul','k'),('st-study2','Tiga pelajar belajar bersama di perpustakaan','l'),('st-selfie2','Tiga kawan selfie dengan buku modul','k')],
  [('st-selfie3','Cikgu Fahmi selfie dengan pelajar','p'),('st-bimbing','Cikgu Fahmi membimbing pelajar di meja','l'),('st-study3','Pelajar belajar bersama ibu di rumah','p'),('st-buku','Pelajar mengangkat buku modul membentuk bulatan','k')]]
# ---- KERATAN AKHBAR: nama akhbar dan berita ini rekaan. Ganti dengan keratan sebenar.
akhbar = {
  'contoh': True, 'nama': 'Berita Mingguan', 'ruang': 'Pendidikan',
  'tajuk': 'Cikgu Fahmi \u2018terror\u2019 AddMaths, bimbing lebih 2,000 pelajar',
  'isi': ['Pernah gagal AddMaths semasa Tingkatan 4, Cikgu Fahmi kini membimbing pelajar yang melalui masalah sama.',
          'Kaedahnya mudah: mula semula dari bab pertama, faham konsep, kemudian latih soalan sedikit demi sedikit.',
          '\u201cPelajar bukan tak pandai. Mereka cuma perlukan masa dan tempat untuk bertanya,\u201d katanya.'],
  'kapsyen': 'Cikgu Fahmi mengajar topik Fungsi Kuadratik.'}
detik_html = ('<!-- DRAF: gambar pelajar dan keratan akhbar masih contoh. -->' if akhbar['contoh'] else '') + (
  '<section class="n2 detik"><div class="w"><div class="hd"><h2>Bersama <span class="or">Cikgu Fahmi</span></h2><p>Dalam kelas, di rumah dan selepas seminar.' + (' <span class="ck-t">Gambar contoh</span>' if akhbar['contoh'] else '') + '</p></div>'
  + '<div class="stk">' + ''.join('<div class="stk-b">' + ''.join(f'<img class="s-{b}" src="aset/{n}.webp" alt="{a}" loading="lazy">' for n, a, b in baris) + '</div>' for baris in stiker) + '</div>'
  + '<article class="akh"><header><span>' + akhbar['ruang'] + '</span><strong>' + akhbar['nama'] + '</strong><span>' + ('Contoh keratan' if akhbar['contoh'] else '') + '</span></header>'
  + '<h3>' + akhbar['tajuk'] + '</h3><div class="akh-i"><figure><img src="aset/cikgu-mengajar.webp" alt="" loading="lazy"><figcaption>' + akhbar['kapsyen'] + '</figcaption></figure><div>' + ''.join(f'<p>{p}</p>' for p in akhbar['isi']) + '</div></div></article></div></section>')

# ---- BUNDLE RM35. Kanvas 1100x640; gambar di tengah (x 230-870).
# (tajuk, penerangan, sisi, y label, lengkung anak panah dari label ke barang)
bundle = [
  ('Kelas live', 'Kelas Asas Bab, Kelas Utama dan Kelas Tutorial, 3 – 4½ jam seminggu.', 'ki', 60, 'M56 74 C120 38 205 46 253 102'),
  ('Rakaman Full HD', 'Ulang tonton tanpa had sehingga SPM 2027.', 'ki', 380, 'M56 394 C110 358 185 362 233 398'),
  ('Buku modul hardcopy', 'Buku bercetak, dihantar ke rumah.', 'bw', 0, 'M411 562 C406 522 440 502 488 497'),
  ('Learning Portal', 'Jadual, Zoom, latihan dan rakaman di satu tempat.', 'ka', 60, 'M1044 74 C985 38 912 44 868 100'),
  ('Group study WhatsApp', 'Tempat anak bertanya di luar waktu kelas.', 'ka', 380, 'M1044 394 C995 358 925 356 876 384')]
TITIK = [(6, 9), (5, 92), (42, 97), (64, 7), (78, 97)]   # kedudukan nombor atas gambar (telefon), peratus
bundle_html = ('<div class="bdl"><div class="bdl-g"><img src="aset/bundle.webp" alt="Pelajar memegang buku modul, dikelilingi kelas live, rakaman, Learning Portal dan group study" width="1400" height="928" loading="lazy">'
  + ''.join(f'<b class="bdl-t" style="left:{x}%;top:{y}%" aria-hidden="true">{n}</b>' for n, (x, y) in enumerate(TITIK, 1)) + '</div>'
  + '<svg class="bdl-p" viewBox="0 0 1100 640" aria-hidden="true"><defs><marker id="ap" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="17" markerHeight="17" markerUnits="userSpaceOnUse" orient="auto"><path d="M1 1 8 5 1 9" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></marker>'
  + ''.join(f'<mask id="bm{n}" maskUnits="userSpaceOnUse" x="0" y="0" width="1100" height="640"><path class="bdl-m" pathLength="1" style="--n:{n}" d="{b[4]}"/></mask>' for n, b in enumerate(bundle, 1)) + '</defs>'
  + ''.join(f'<g mask="url(#bm{n})"><path d="{b[4]}" fill="none" stroke="#fff" stroke-width="3.500" stroke-linecap="round" stroke-dasharray="0 9" marker-end="url(#ap)"/></g>' for n, b in enumerate(bundle, 1)) + '</svg>'
  + '<ol class="bdl-l">' + ''.join(f'<li class="b-{b[2]}" style="--y:{b[3]/6.4:.2f}%"><b>{n}</b><div><h3>{b[0]}</h3><p>{b[1]}</p></div></li>' for n, b in enumerate(bundle, 1)) + '</ol></div>')

testi_html = ('<!-- DRAF: testimoni masih contoh. Nota ini tidak kelihatan pada page, tetapi menahan bina-live.py. -->' if ada_contoh else '') + '<ul class="wa-g" tabindex="0" aria-label="Testimoni WhatsApp">' + ''.join(kad_testi(*t) for t in testi) + '</ul>'

faq = [
 ('Bagaimana kaedah pengajaran dilaksanakan?', ['Kelas Live dengan komunikasi suara 2 hala. Pelajar boleh bertanya secara voice.', 'Pertanyaan dan perbincangan di luar waktu kelas melalui Group WhatsApp Pelajar.', 'Rakaman Full HD 1080p bagi setiap Kelas Live dimasukkan ke dalam Learning Portal selepas kelas. Boleh ulang tonton tanpa had, dan disimpan hingga tamat SPM 2027.']),
 ('Modul disediakan dalam bentuk hardcopy atau softcopy?', ['Buku hardcopy, dipos ke alamat setiap pelajar. Ditulis dan disusun oleh kumpulan guru pakar AddMaths dari SBP.']),
 ('Bagaimana jika anak saya tidak faham?', ['Bertanya secara voice ketika Kelas Live. Melalui chat juga dibenarkan.', 'Bertanya di Group WhatsApp Pelajar jika di luar waktu kelas.']),
 ('Anak saya tinggal di asrama. Sesuai?', ['Sesuai. Sebahagian pelajar kami ialah pelajar asrama, dan rakaman Full HD 1080p disediakan untuk mereka.', 'Tidak faham ketika menonton rakaman? Tanya dalam Group WhatsApp Pelajar. Group ini juga diwujudkan untuk pelajar yang mengikuti program secara rakaman.']),
 ('Anak saya pelajar DLP. Sesuai?', ['Sesuai, kerana AddMaths dan Math 95% bermain dengan nombor. Pelajar hanya perlu tahu beberapa key terms bagi setiap bab.', 'Buku Modul Hardcopy disediakan dalam dual-language, English key terms digunakan ketika kelas, dan ada list of key terms untuk rujukan.']),
 ('Apa kelebihan program ini berbanding program online yang lain?', ['Kelas Live 3 – 4½ jam seminggu, mencukupi untuk subjek berat seperti AddMaths.', 'Pelajar boleh bertanya secara voice semasa kelas, dan dalam WhatsApp Group selepas kelas.', 'Buku Modul Hardcopy disusun oleh guru pakar AddMaths SBP.', 'Rakaman Full HD 1080p boleh diulang tonton pada skrin besar atau projector, tanpa had sehingga SPM 2027.', 'Mengajar semula dari awal, bermula Bab 1 Fungsi pada Sesi September.'])]
faq_html = ''.join(f'<details{" open" if i == 0 else ""}><summary>{e(q)}</summary>{"".join(f"<p>{e(x)}</p>" for x in a)}</details>' for i, (q, a) in enumerate(faq))

masalah = [
 ('m1-asas', 'Pelajar merenung buku latihan yang separuh kosong', 'Asas anak tak kuat, bab baru dah mula', 'Algebra masih tersangkut, tapi kelas di sekolah dah masuk topik seterusnya. Makin lama, makin banyak yang dia tak faham.'),
 ('m2-stuck', 'Pelajar buntu di tengah jalan kira', 'Dia kata faham, tapi buntu bila buat sendiri', 'Tengok contoh nampak mudah. Bila soalan diubah sikit, dia tak tahu nak mula dari mana.'),
 ('m3-malu', 'Pelajar teragak-agak mengangkat tangan di dalam kelas', 'Anak malu nak tanya cikgu', 'Dia takut soalannya nampak bodoh, jadi dia diam. Balik rumah, anda pun mungkin dah lupa AddMaths untuk bantu.'),
 ('m4-masa', 'Pelajar risau di meja belajar pada waktu malam', 'SPM makin dekat, topik masih bertimbun', 'Anak nak ulang kaji, tapi tak tahu bab mana dulu. Akhirnya AddMaths ditolak ke esok.')]
masalah_html = ''.join(f'<li><div class="vid"><video src="aset/{f}.mp4" poster="aset/{f}.webp" aria-label="{a}" width="1280" height="720" muted loop playsinline preload="none"></video><button type="button" aria-label="Main atau jeda video">▶</button></div><h3>{t}</h3><p>{d}</p></li>' for f, a, t, d in masalah)

borang = (f'<div id="bcl-payment-form" data-url="{FORM_URL}"></div><script src="https://bcl.my/js/bc-encrypted-payment-embed.js"></script>'
          if FORM_URL else '<p class="slot"><b>DRAF:</b> borang bayaran BCL akan berada di sini.</p>')

CSS = """
@import url('https://fonts.googleapis.com/css2?family=Kaushan+Script&family=Outfit:wght@700;800&family=Quicksand:wght@500;600;700&display=swap');
body{margin:0}html{scroll-behavior:smooth}
.eb{--n:#061a3d;--n2:#0c2856;--g:#2a4577;--o:#ffa514;--o2:#c44100;--s:#c9d4ea;--t:#3c4a68;font:600 17px/1.6 Quicksand,system-ui,sans-serif;color:#fff;background:var(--n);overflow-x:clip}
.eb *{box-sizing:border-box}.eb h1,.eb h2,.eb h3,.eb h4,.eb p,.eb ul,.eb ol{margin:0;padding:0}.eb ul,.eb ol{list-style:none}
.eb h1,.eb h2,.eb h3,.eb h4{font-family:Outfit,system-ui,sans-serif;font-weight:800;line-height:1.12;letter-spacing:-.015em;text-wrap:balance}
.eb h1{font-size:clamp(52px,7.4vw,92px);line-height:.98;margin-bottom:26px}.eb h2{font-size:clamp(30px,4vw,50px)}.eb h3{font-size:22px;line-height:1.25}
.eb h1 i{font-style:normal;color:var(--o)}
.eb .sk{display:inline-block;font:400 .82em/1.2 'Kaushan Script',cursive;letter-spacing:0;color:var(--n);background:var(--o);padding:.06em .34em .12em;margin-top:.14em;border-radius:14px 6px 18px 8px;transform:rotate(-2deg)}
.eb .or{color:var(--o)}.eb p{color:var(--s)}.eb p b{color:#fff}
.eb section{padding:clamp(56px,7vw,100px) 20px}.eb .w{max-width:1100px;margin:0 auto}
.eb .cerah{background:#fff;color:var(--n)}.eb .cerah p{color:var(--t)}.eb .cerah p b{color:var(--n)}.eb .cerah .or{color:var(--o2)}
.eb .n2{background:var(--n2)}
.eb .hd{max-width:760px;margin-bottom:clamp(30px,4vw,52px)}.eb .hd p{margin-top:14px;font-size:19px}
.eb .ik{width:30px;height:30px;fill:none;stroke:currentColor;stroke-width:1.7;stroke-linecap:round;stroke-linejoin:round;flex:none;background:var(--o);color:var(--n);padding:12px;border-radius:50%;box-sizing:content-box}
.eb .dua{display:grid;grid-template-columns:1.05fr 1fr;gap:clamp(32px,5vw,72px);align-items:center}
.eb .hero{position:relative;overflow:hidden}.eb .hero>.w{position:relative;z-index:1}
.eb .lt{position:absolute;inset:0;width:100%;height:100%;fill:none;stroke:#9fc0f5;stroke-width:2.2;stroke-linecap:round;stroke-linejoin:round;opacity:.34;pointer-events:none}.eb .lt-m{display:none}
.eb .lt text{fill:#b9d2fa;stroke:none;font-family:Cambria,"Times New Roman",serif;font-style:italic}.eb .lt .ox{stroke:var(--o)}.eb .lt .od{fill:var(--o);stroke:none}.eb .lt .pk{stroke-width:1.3}.eb .lt .kt{stroke:#6f95d6;stroke-width:1;opacity:.42}.eb .lt .kp{stroke:none}
.eb .hero{background:radial-gradient(circle at 88% 12%,rgb(255 165 20/.24),transparent 44%)}
.eb .poster{display:block;width:100%;max-width:480px;height:auto;margin:0 auto;filter:drop-shadow(0 18px 30px rgb(0 0 0/.38))}
.eb .mok{display:grid;grid-template-columns:1fr 1fr;gap:clamp(24px,3vw,40px);list-style:none;margin:0;padding:0}.eb .mok-g{background:#d5e0f3;border-radius:24px;padding:clamp(20px,3vw,40px);margin-bottom:22px}.eb .mok img{display:block;width:100%;height:auto;filter:drop-shadow(0 16px 18px rgb(6 26 61/.26))}.eb .mok p{margin-top:6px}
@media(prefers-reduced-motion:no-preference){.eb .mok img{animation:eb-apung 6s ease-in-out infinite}.eb .mok li+li img{animation-delay:-3s}}
@keyframes eb-apung{50%{transform:translateY(-10px)}}
@media(max-width:700px){.eb .mok{grid-template-columns:1fr;gap:34px}}
.eb .ck-g{align-self:stretch;display:flex;align-items:flex-end;justify-content:center;background:var(--o);border-radius:28px;padding:36px 20px 0;overflow:hidden}.eb .ck-g img{display:block;width:100%;max-width:440px;height:auto}
.eb .ck-j{font-size:19px;margin-top:8px}.eb .ck-t{display:inline-block;background:var(--o);color:var(--n);font-weight:700;font-size:13px;border-radius:6px;padding:2px 9px;margin-left:6px;vertical-align:2px}
.eb .ck-c{margin-top:22px;display:grid;gap:14px;font-size:18px}.eb .ck-a{display:flex;flex-wrap:wrap;gap:18px 44px;margin:28px 0 0}.eb .ck-a div{display:flex;flex-direction:column-reverse}.eb .ck-a dd{margin:0;color:var(--o);font:800 38px/1.1 Outfit,sans-serif}.eb .ck-a dt{color:var(--s);font-size:17px;margin-top:4px}
.eb .ck-s{grid-column:1/-1;list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(4,1fr);gap:24px}.eb .ck-s li{border-top:3px solid var(--o);padding-top:16px}.eb .ck-s b{color:var(--o);font:800 22px Outfit,sans-serif}.eb .ck-s h3{font-size:19px;margin-top:4px}.eb .ck-s p{font-size:16px;margin-top:6px}
@media(max-width:860px){.eb .ck-s{grid-template-columns:1fr 1fr}}@media(max-width:560px){.eb .ck-s{grid-template-columns:1fr}.eb .ck-g{padding-top:24px}.eb .ck-g img{max-width:300px}}
.eb .detik{padding-top:0;overflow:hidden}.eb .stk-b{display:flex;justify-content:center}.eb .stk-b+.stk-b{margin-top:-26px}
.eb .stk img{display:block;height:clamp(200px,24vw,300px);object-fit:cover;border:9px solid #fff;border-radius:20px;box-shadow:0 10px 22px rgb(3 14 36/.45);position:relative;transition:transform .25s ease-out}.eb .s-l{aspect-ratio:3/2}.eb .s-k{aspect-ratio:1}.eb .s-p{aspect-ratio:4/5}
.eb .stk img+img{margin-left:-18px}.eb .stk img:nth-child(odd){transform:rotate(-3.5deg)}.eb .stk img:nth-child(even){transform:rotate(3deg) translateY(10px);z-index:1}.eb .stk-b:nth-child(2) img:nth-child(odd){transform:rotate(4deg)}.eb .stk-b:nth-child(2) img:nth-child(even){transform:rotate(-2.5deg)}.eb .stk img:hover{transform:rotate(0) scale(1.06);z-index:3}
.eb .akh{max-width:880px;margin:72px auto 0;background:#f4eddc;color:#1c1a16;padding:30px clamp(20px,4vw,46px) 48px;transform:rotate(-1.4deg);filter:drop-shadow(0 16px 24px rgb(3 14 36/.5));clip-path:polygon(0 1%,9% 0,22% 1%,37% 0,52% 1.2%,68% 0,84% 1%,100% 0,99.4% 24%,100% 49%,99.2% 76%,100% 98%,88% 100%,73% 98.6%,58% 100%,41% 98.8%,26% 100%,12% 98.7%,0 100%,.7% 71%,0 46%,.6% 22%)}
.eb .akh header{display:grid;grid-template-columns:1fr auto 1fr;align-items:end;gap:14px;border-bottom:4px double #1c1a16;padding-bottom:10px;font-size:15px;font-weight:700}.eb .akh header span:last-child{text-align:right;color:#a83200}.eb .akh strong{font:900 clamp(27px,4.600vw,48px)/1 Georgia,serif}
.eb .akh h3{font:700 clamp(27px,3.800vw,42px)/1.12 Georgia,serif;margin:20px 0 18px;color:#1c1a16}.eb .akh-i{display:grid;grid-template-columns:1.1fr 1fr;gap:26px}.eb .akh figure{margin:0}.eb .akh figure img{display:block;width:100%;aspect-ratio:3/2;object-fit:cover;filter:grayscale(1) contrast(1.08)}.eb .akh figcaption{font-size:14px;margin-top:7px;color:#4d483d}.eb .akh p{font:400 17px/1.5 Georgia,serif;color:#1c1a16}.eb .akh p+p{margin-top:10px}
@media(max-width:700px){.eb .stk{display:grid;grid-template-columns:1fr 1fr;grid-auto-flow:dense;gap:6px}.eb .stk-b{display:contents}.eb .stk img{width:100%;height:auto;border-width:6px;border-radius:15px}.eb .stk img+img{margin-left:0}.eb .stk .s-l{grid-column:span 2}.eb .stk .s-p{aspect-ratio:1}.eb .akh{margin-top:48px}.eb .akh-i{grid-template-columns:1fr}.eb .akh header{grid-template-columns:1fr 1fr}.eb .akh strong{grid-column:1/-1;grid-row:1;text-align:center;font-size:34px}}
.eb #daftar{scroll-margin-top:20px}.eb .pkj{text-align:center}
.eb .bdl{position:relative;max-width:1100px;margin:20px auto 64px;aspect-ratio:1100/640}.eb .bdl-g{position:absolute;left:20.900%;top:0;width:58.200%;height:88%;display:flex;align-items:center}.eb .bdl-g img{display:block;width:100%;height:auto;filter:drop-shadow(0 18px 26px rgb(3 14 36/.45))}
.eb .bdl-p{position:absolute;inset:0;width:100%;height:100%;overflow:visible}.eb .bdl-m{fill:none;stroke:#fff;stroke-width:34;stroke-dasharray:1.300;stroke-dashoffset:0}
.eb .bdl-l{list-style:none;margin:0;padding:0;text-align:left}.eb .bdl-l li{position:absolute;top:var(--y);width:19%}.eb .bdl-l .b-ki{left:0}.eb .bdl-l .b-ka{right:0;text-align:right}.eb .bdl-l .b-ka b{margin-left:auto}.eb .bdl-l .b-bw{top:88.500%;left:50%;width:auto;transform:translateX(-50%);display:flex;gap:14px;align-items:center}.eb .bdl-l h3{font-size:20px;line-height:1.2}.eb .bdl-l p{font-size:16px;margin-top:4px}
.eb .bdl-l b,.eb .bdl-t{display:grid;place-items:center;width:42px;height:42px;border-radius:50%;background:var(--o);color:var(--n);font:800 21px/1 Outfit,sans-serif;flex:none}.eb .bdl-l b{margin-bottom:10px}.eb .bdl-l .b-bw b{margin:0}.eb .bdl-t{display:none}
@media(prefers-reduced-motion:no-preference){.eb .bdl.sedia .bdl-m{stroke-dashoffset:1.300}.eb .bdl.sedia.jalan .bdl-m{stroke-dashoffset:0;transition:stroke-dashoffset .7s ease-out calc(var(--n)*.25s)}}
@media(max-width:960px){.eb .bdl{aspect-ratio:auto;margin-bottom:48px}.eb .bdl-g{position:relative;left:auto;width:100%;max-width:640px;height:auto;margin:0 auto}.eb .bdl-p{display:none}.eb .bdl-t{display:grid;position:absolute;width:32px;height:32px;font-size:17px;transform:translate(-50%,-50%);border:2px solid #fff}.eb .bdl-l{display:grid;gap:18px;margin:28px auto 0;max-width:560px}.eb .bdl-l li,.eb .bdl-l .b-bw{position:static;width:auto;transform:none;display:flex;gap:14px;align-items:flex-start}.eb .bdl-l .b-ka{text-align:left}.eb .bdl-l b,.eb .bdl-l .b-ka b,.eb .bdl-l .b-bw b{margin:0;width:36px;height:36px;font-size:18px}}
.eb .sub{font-size:20px;max-width:31em;margin-bottom:28px}
.eb .btn{display:inline-block;background:var(--o);color:var(--n);font:800 20px/1.3 Outfit,system-ui,sans-serif;padding:19px 36px;border-radius:14px;text-decoration:none;transition:background-color .2s}
.eb .btn:hover{background:#ffbd52}.eb a:focus-visible,.eb summary:focus-visible{outline:3px solid #3f8cff;outline-offset:3px}
.eb .kecil{margin-top:12px}.eb .beli{margin-top:48px;text-align:center}
.eb .skrin{background:#fff;color:var(--n);border-radius:20px;border:10px solid #01091a;box-shadow:0 26px 60px rgb(0 0 0/.4);padding:22px}
.eb .skrin p{color:var(--t)}
.eb .lv{display:inline-block;background:#d3141d;color:#fff;font:700 15px/1 Outfit,sans-serif;padding:8px 12px;border-radius:7px;margin-bottom:14px}
.eb .papan{display:grid;grid-template-columns:auto 1fr;gap:18px;align-items:center}.eb .papan li{margin-top:6px;color:var(--t)}
.eb .graf{width:100%}.eb .graf path{fill:none;stroke-linecap:round}.eb .paksi{stroke:#8593b3;stroke-width:2}.eb .lengkung{stroke:var(--o2);stroke-width:4}.eb .graf text{font:700 17px Quicksand,sans-serif;fill:var(--n)}
.eb .suara{display:flex;gap:10px;align-items:center;border-top:1px solid #dde4f0;margin-top:16px;padding-top:14px;font-size:16px}
.eb .suara span{display:flex;gap:3px;align-items:center;height:22px}.eb .suara i{width:4px;height:100%;background:var(--o2);border-radius:4px;animation:bunyi 1.1s ease-in-out infinite alternate}.eb .suara i:nth-child(2n){animation-delay:-.5s}.eb .suara i:nth-child(3n){animation-delay:-.8s}
@keyframes bunyi{from{transform:scaleY(.25)}to{transform:scaleY(1)}}
.eb .tiga{display:grid;grid-template-columns:repeat(3,1fr);gap:22px;margin-top:clamp(40px,5vw,64px);border-top:1px solid var(--g);padding-top:32px}
.eb .tiga li,.eb .senarai li{display:flex;gap:16px;align-items:flex-start}
.eb .masalah{display:grid;grid-template-columns:1fr 1fr;gap:clamp(32px,4vw,52px) clamp(22px,3vw,40px)}.eb .vid{position:relative;margin-bottom:18px}.eb .vid video{display:block;width:100%;height:auto;aspect-ratio:16/9;object-fit:cover;border-radius:20px;background:var(--n)}.eb .vid button{position:absolute;right:12px;bottom:12px;width:44px;height:44px;border:0;border-radius:50%;background:rgb(6 26 61/.78);color:#fff;font:700 15px/1 system-ui,sans-serif;cursor:pointer}.eb .vid button:focus-visible{outline:3px solid var(--o);outline-offset:2px}.eb .masalah h3{font-size:25px}.eb .masalah p{margin-top:8px}
.eb .titik{margin-top:48px;border-top:3px solid var(--o);padding-top:24px;font-size:clamp(20px,2.4vw,26px);line-height:1.45;max-width:820px}
.eb .langkah{counter-reset:l}.eb .langkah li{counter-increment:l;display:grid;grid-template-columns:84px 1fr 1.25fr;gap:24px;align-items:center;padding:28px 0;border-top:1px solid var(--g)}
.eb .langkah li:before{content:counter(l);font:800 34px/68px Outfit,sans-serif;width:68px;text-align:center;border:4px solid var(--o);color:var(--o);border-radius:50%}
.eb .langkah h3{font-size:30px}
.eb .hasil{display:grid;grid-template-columns:repeat(4,1fr);gap:20px;border-top:1px solid var(--g);padding-top:32px}.eb .hasil .ik{margin-bottom:12px}
.eb .senarai{display:grid;gap:26px}
.eb .chat{background:#e9e2d6;border-radius:24px;padding:22px;display:grid;gap:12px}.eb .chat p{color:#16233d;background:#fff;border-radius:4px 16px 16px;padding:12px 16px;max-width:84%;font-size:16px}.eb .chat p.b{background:#d6f7c9;border-radius:16px 4px 16px 16px;justify-self:end}.eb .chat small{font-size:15px;color:#4a4a42;text-align:center}
.eb .kad{display:grid;grid-template-columns:repeat(3,1fr);gap:20px}.eb .kad li{background:#fff;color:var(--n);border-radius:20px;border-bottom:7px solid var(--o);padding:28px 24px}.eb .kad p{color:var(--t);margin-top:6px}.eb .kad .ik{background:var(--n);color:var(--o);margin-bottom:16px}
.eb .portal{padding:0;overflow:hidden;display:grid;grid-template-columns:170px 1fr}.eb .portal nav{background:#eef2f9;padding:20px 12px;font-size:15px}.eb .portal nav b{display:block;font:800 19px Outfit,sans-serif;padding:0 8px 12px}.eb .portal nav span{display:block;padding:9px 10px;border-radius:8px}.eb .portal nav span:nth-of-type(1){background:var(--n);color:#fff}
.eb .pi{padding:20px;display:grid;gap:14px}.eb .pi>div{border:1px solid #d8e0ee;border-radius:12px;padding:14px;font-size:16px}
.eb .pi em{display:inline-block;font-style:normal;background:#0b5cff;color:#fff;border-radius:8px;padding:7px 14px;margin-top:8px}
.eb table{width:100%;border-collapse:separate;border-spacing:0 12px}.eb th,.eb td{text-align:left;padding:22px 26px}.eb th{background:var(--n2);border:2px solid #fff;border-right:0;border-radius:16px 0 0 16px;font:800 28px/1.2 Outfit,sans-serif}.eb th small{display:block;color:var(--o);font-size:17px}.eb td{background:#fff;color:var(--n);border:2px solid #fff;border-radius:0 16px 16px 0;font:800 clamp(24px,3.4vw,36px)/1.1 Outfit,sans-serif}.eb td small{display:block;font-size:17px}
.eb .nota{margin-top:14px}
.eb .buku{display:block;width:100%;max-width:500px;height:auto;margin:auto}
.eb .percuma{display:inline-block;background:#c9151d;color:#fff;font:800 18px/1.2 Outfit,sans-serif;padding:10px 16px;border-radius:10px;margin-bottom:18px}
.eb .dua .senarai{margin-top:28px}
.eb .tl{position:relative;max-width:980px;margin:0 auto;padding-bottom:20px}
.eb .tl:before,.eb .tl .isi{content:"";position:absolute;left:50%;top:0;bottom:0;width:4px;margin-left:-2px;border-radius:4px;background:#d5deed}.eb .tl .isi{background:var(--o);transform-origin:top}
.eb .fh{position:relative;width:max-content;max-width:100%;margin:0 auto 34px;background:var(--n);border-radius:16px;padding:14px 30px;text-align:center}.eb .fh h3{color:#fff;font-size:25px}.eb .cerah .fh p{color:var(--o);font-size:16px}.eb ol+.fh{margin-top:44px}
.eb .bln{position:relative;width:50%;padding-right:46px}.eb .bln:nth-child(even){margin-left:50%;padding:0 0 0 46px}.eb .bln+.bln{margin-top:-56px}
.eb .bln:before{content:"";box-sizing:border-box;position:absolute;right:-14px;top:24px;width:28px;height:28px;border-radius:50%;background:var(--o);border:5px solid #fff;box-shadow:0 0 0 3px var(--o);z-index:1;transition:background-color .35s,box-shadow .35s,transform .35s cubic-bezier(.22,1,.36,1)}.eb .bln:nth-child(even):before{right:auto;left:-14px}
.eb .kd{border:2px solid #d5deed;border-radius:18px;padding:20px 24px;background:#fff;transition:opacity .5s,transform .5s cubic-bezier(.22,1,.36,1),border-color .5s}
@media(prefers-reduced-motion:no-preference){.eb .lt .hf{animation:eb-hf 14s linear infinite both}.eb .lt .lk{stroke-dasharray:1;animation:eb-lk 14s ease-in-out infinite both}}
@keyframes eb-hf{0%{fill-opacity:0}1%,82%{fill-opacity:1}86%,100%{fill-opacity:0}}@keyframes eb-lk{0%{stroke-dashoffset:1;stroke-opacity:1}20%,82%{stroke-dashoffset:0;stroke-opacity:1}87%,100%{stroke-dashoffset:0;stroke-opacity:0}}
.eb .kd{position:relative;overflow:hidden}.eb .kd h4,.eb .kd p{position:relative;z-index:1}
.eb .sn{position:absolute;right:14px;top:50%;height:88%;max-height:170px;transform:translateY(-50%);fill:none;stroke:#2f5fae;stroke-width:2.6;stroke-linecap:round;stroke-linejoin:round;opacity:.4;pointer-events:none}
.eb .sn .ox{stroke:#e07a00}.eb .sn .od,.eb .sn .jl,.eb .sn .nd{fill:#e07a00;stroke:none}.eb .sn .px{stroke:#8fa6cc;stroke-width:1.8}.eb .sn .br{fill:#ffc266;stroke:none;transform-box:fill-box;transform-origin:bottom}.eb .sn .is{fill:#ffc266;stroke:none}.eb .sn .dr{stroke-dasharray:1;stroke-dashoffset:0}
.eb .sn .nd{transform-box:fill-box;transform-origin:center}.eb .sn .pt{transform-origin:70px 36px;transform:rotate(-60deg)}.eb .sn .jl{offset-distance:70%;offset-rotate:0deg}.eb .sn .tg{transform:translate(58px,62px) rotate(8deg)}
.eb .sn.main .dr{animation:eb-dr 5s ease-in-out infinite}.eb .sn.main .jl{animation:eb-jl 5s ease-in-out infinite alternate}.eb .sn.main .nd{animation:eb-nd 2.4s ease-in-out infinite}.eb .sn.main .br{animation:eb-br 4s ease-in-out infinite}.eb .sn.main .pt{animation:eb-pt 9s linear infinite}.eb .sn.main .is{animation:eb-is 5s ease-in-out infinite}.eb .sn.main .ay{animation:eb-ay 4s linear infinite}.eb .sn.main .tk{animation:eb-ta 4s ease-in-out infinite}.eb .sn.main .tk.b{animation-name:eb-tb}.eb .sn.main .tg{animation:eb-tg 6s ease-in-out infinite alternate}
.eb .sn .tk.b{stroke:#e07a00}
@keyframes eb-dr{0%{stroke-dashoffset:1;opacity:1}40%,88%{stroke-dashoffset:0;opacity:1}100%{stroke-dashoffset:0;opacity:0}}@keyframes eb-jl{from{offset-distance:0%}to{offset-distance:100%}}@keyframes eb-nd{50%{transform:scale(1.5)}}@keyframes eb-br{0%{transform:scaleY(.08)}40%,85%{transform:scaleY(1)}100%{transform:scaleY(.08)}}@keyframes eb-pt{from{transform:rotate(0)}to{transform:rotate(-360deg)}}@keyframes eb-is{0%{opacity:0}45%,85%{opacity:1}100%{opacity:0}}@keyframes eb-ay{to{transform:translateX(-60px)}}@keyframes eb-ta{0%,20%{transform:none}50%,70%{transform:translateX(40px)}100%{transform:none}}@keyframes eb-tb{0%,20%{transform:none}50%,70%{transform:translateX(-40px)}100%{transform:none}}@keyframes eb-tg{0%{transform:translate(24px,42px) rotate(56deg)}45%{transform:translate(58px,62px) rotate(8deg)}100%{transform:translate(110px,37px) rotate(-52deg)}}
.eb .kd h4{color:var(--o2);font-size:22px;margin-bottom:10px}.eb .kd p{margin-bottom:8px;line-height:1.4}.eb .kd p:last-child{margin-bottom:0}.eb .kd span{display:block;font-size:16px}
.eb .tl.gerak .bln:not(.on) .kd{opacity:0;transform:translateX(-28px)}.eb .tl.gerak .bln:nth-child(even):not(.on) .kd{transform:translateX(28px)}
.eb .tl.gerak .bln:not(.on):before{background:#fff;box-shadow:0 0 0 3px #b9c6dc;transform:scale(.7)}.eb .tl .bln.on .kd{border-color:var(--o)}
.eb .harga{max-width:600px;margin:0 auto;background:#fff;color:var(--n);border-radius:28px;border-top:12px solid var(--o);padding:clamp(28px,5vw,48px);text-align:center}.eb .harga p{color:var(--t)}.eb .harga .rm{font:800 clamp(72px,11vw,104px)/1 Outfit,sans-serif;color:var(--n);margin:18px 0 4px}
.eb .harga ul{text-align:left;margin:26px 0;border-top:1px solid #dde4f0}.eb .harga li{position:relative;padding:12px 0 12px 42px;border-bottom:1px solid #dde4f0}.eb .harga ul{list-style:none;padding-left:0}.eb .harga li::before{content:"";position:absolute;left:0;top:12px;width:28px;height:28px;border-radius:50%;background:#1d7d35 url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 28 28' fill='none' stroke='%23fff' stroke-width='3' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='m8 14.500 4 4 8-9'/%3E%3C/svg%3E") center/100%}
.eb .slot{border:2px dashed #8593b3;border-radius:14px;padding:44px 20px}.eb .harga .slot b{color:var(--n)}
.eb .slot.dr{border-color:var(--o);padding:14px 20px;margin-bottom:28px;text-align:center}
.eb .wa-g{columns:3;column-gap:22px}.eb .wa-k{position:relative;break-inside:avoid;margin-bottom:22px;border-radius:18px;overflow:hidden;background:#efe7dc}
.eb .wa-h{display:flex;gap:12px;align-items:center;background:#0b5d52;color:#fff;padding:12px 16px}.eb .wa-h>span{width:42px;height:42px;border-radius:50%;background:#dfe6ea;color:#0b5d52;font:800 19px/42px Outfit,sans-serif;text-align:center;flex:none}.eb .wa-h h3{font-size:18px}.eb .wa-h small{font-size:15px;color:#d3ebe6}
.eb .wa-b{padding:16px 14px;display:grid;gap:8px}.eb .wa-b p{justify-self:start;max-width:90%;background:#fff;color:#14202b;border-radius:3px 12px 12px;padding:8px 12px;font-size:16px;line-height:1.45}.eb .wa-b p.b{justify-self:end;background:#d9fdd3;border-radius:12px 3px 12px 12px}.eb .wa-b small{display:block;text-align:right;font-size:13px;color:#5b6872}
.eb .ctg{position:absolute;right:12px;top:18px;background:var(--o);color:var(--n);font:700 14px/1 Outfit,sans-serif;padding:7px 10px;border-radius:7px;z-index:1}
.eb .mq{display:grid;grid-template-columns:repeat(3,1fr);gap:22px;height:660px;overflow:hidden;-webkit-mask:linear-gradient(transparent,#000 9%,#000 91%,transparent);mask:linear-gradient(transparent,#000 9%,#000 91%,transparent)}
.eb .mq ul{list-style:none;margin:0;padding:0;align-self:start;animation:eb-mt var(--t,50s) linear infinite}.eb .mq ul:nth-child(even){animation-direction:reverse}
.eb .mq.henti ul,.eb .mq.luar ul,.eb .mq:hover ul{animation-play-state:paused}
.eb .mq.datar{display:block;height:auto;margin:0 -20px;-webkit-mask:linear-gradient(90deg,transparent,#000 6%,#000 94%,transparent);mask:linear-gradient(90deg,transparent,#000 6%,#000 94%,transparent)}.eb .mq.datar ul{display:flex;align-items:flex-start;width:max-content;animation-name:eb-md}.eb .mq.datar .wa-k{flex:none;width:286px;margin:0 14px 18px 0}
.eb .mq-b{display:block;margin:18px auto 0;min-height:44px;padding:8px 20px;border:1px solid #6f86b5;border-radius:10px;background:transparent;color:#fff;font:600 16px Quicksand,sans-serif;cursor:pointer}
@keyframes eb-mt{to{transform:translateY(-50%)}}@keyframes eb-md{to{transform:translateX(-50%)}}
.eb .faq{max-width:800px}.eb details{border-bottom:1px solid #cfd8e8;padding:20px 0}.eb summary{cursor:pointer;font:700 21px/1.35 Outfit,sans-serif}.eb details p{margin-top:10px}
.eb .btn.wa{background:#167a34;color:#fff}.eb .btn.wa:hover{background:#0f6128}
.eb footer{border-top:1px solid var(--g);padding:44px 20px;font-size:16px}.eb footer p{margin-bottom:10px}.eb footer a{color:#fff}
@media(max-width:860px){.eb .dua,.eb .tiga{grid-template-columns:1fr}.eb .kad,.eb .hasil{grid-template-columns:1fr 1fr}.eb .langkah li{grid-template-columns:72px 1fr;gap:8px 18px}.eb .langkah li>p{grid-column:2}}
@media(max-width:960px){.eb .wa-g{columns:2}}
@media(max-width:700px){.eb .sn{right:8px;opacity:.24}.eb .wa-g{columns:auto;display:flex;gap:14px;overflow-x:auto;scroll-snap-type:x mandatory;margin:0 -20px;padding:0 20px 14px;align-items:flex-start}.eb .wa-k{flex:0 0 84%;scroll-snap-align:center;margin:0}.eb .tl:before,.eb .tl .isi{left:12px}.eb .fh{margin-left:0;text-align:left;padding:12px 22px}.eb .bln,.eb .bln:nth-child(even){width:100%;margin-left:0;padding:0 0 0 42px}.eb .bln+.bln{margin-top:18px}.eb .bln:before,.eb .bln:nth-child(even):before{left:0;right:auto}.eb .tl.gerak .bln:not(.on) .kd{transform:translateX(24px)}}
@media(max-width:700px){.eb .lt-d{display:none}.eb .lt-m{display:block;opacity:.24}}
@media(max-width:560px){.eb .hero{background:var(--n)}.eb .poster{max-width:330px}.eb #bcl-payment-form{margin:0 -26px}.eb .masalah{grid-template-columns:1fr}.eb .kad{grid-template-columns:1fr}.eb .portal{grid-template-columns:1fr}.eb .portal nav span:nth-of-type(n+3){display:none}.eb .btn{display:block;text-align:center}.eb th,.eb td{padding:16px}.eb th{font-size:22px}.eb .papan{grid-template-columns:1fr}.eb .hasil{gap:28px 16px}}
@media(prefers-reduced-motion:reduce){.eb .suara i{animation:none}html{scroll-behavior:auto}}
"""

body = f"""
<section class="hero">{hero_latar}<div class="w"><div class="dua"><div>
<h1>Add<i>Maths</i><br><span class="sk">Start Now</span></h1>
<p class="sub"><b>Anak anda susah nak faham AddMaths?</b> Kelas live online ini mula semula dari asas, dengan guru yang boleh ditanya terus dan latihan yang konsisten hingga SPM.</p>
<a class="btn" href="#daftar">Daftarkan anak saya</a><p class="kecil">Hanya <b>RM35 sebulan</b></p></div>
<img class="poster" src="aset/poster-hero.webp" alt="Poster Kelas Online AddMaths, RM35 sebulan. Pelajar memegang buku modul Matematik Tambahan." width="999" height="1300" fetchpriority="high"></div>
{kad([('live','Live Online Class','Minimum 3 jam seminggu.'),('main','Rakaman Full HD','Anak ulang kaji bila-bila masa.'),('group','Group Study WhatsApp','Anak boleh bertanya di luar waktu kelas.')],'tiga')}
</div></section>

<section class="cerah"><div class="w"><div class="hd"><h2>Anak anda lemah AddMaths, atau <span class="or">asasnya yang tertinggal?</span></h2><p>Mungkin anda pernah nampak salah satu daripada ini di rumah.</p></div>
<ul class="masalah">{masalah_html}</ul>
<p class="titik"><b>Bukan sebab anak anda tak pandai.</b> Selalunya dia cuma perlu mula semula dari asas, dengan masa yang cukup dan tempat untuk bertanya.</p></div></section>

<section class="n2"><div class="w"><div class="hd"><h2>Masa pembelajaran <span class="or">lebih berbanding</span> program lain</h2><p>Sistem berstruktur untuk bimbing anak anda dari akar umbi hingga mahir menjawab soalan format peperiksaan.</p></div>
<ol class="langkah">{''.join(f'<li><h3>{a}</h3><p>{b} <b>{c}</b></p></li>' for a, b, c in struktur)}</ol>
{kad([('sasar','Asas kuat','Faham dari akar umbi.'),('naik','Kuasai konsep','Kupasan mendalam setiap topik.'),('senarai','Latih dan kuasai','Soalan pelbagai aras selepas setiap bab.'),('piala','Bersiap SPM','Mahir jawab soalan peperiksaan.')],'hasil')}
</div></section>

<section class="cerah"><div class="w"><div class="hd"><h2>Kelas live online <span class="or"><span style="white-space:nowrap">3 – 4½ jam</span> seminggu</span></h2><p>Anak belajar dari rumah, dengan guru yang membimbing.</p></div>
<ul class="mok"><li><div class="mok-g"><img src="aset/mock-live.webp" alt="Laptop memaparkan kelas AddMaths secara live dengan guru dan pelajar" width="1000" height="703" loading="lazy"></div><h3>Kelas interaktif secara live</h3><p>Anak boleh bertanya terus semasa kelas.</p></li>
<li><div class="mok-g"><img src="aset/mock-rakaman.webp" alt="Tablet dan telefon memaparkan rakaman kelas mengikut bab" width="1000" height="704" loading="lazy"></div><h3>Rakaman disediakan</h3><p>Anak boleh ulang tonton sehingga benar-benar faham.</p></li></ul></div></section>

{cikgu_html}
{detik_html}

<section><div class="w dua"><div class="chat"><small>Contoh perbualan</small><p>Cikgu, kenapa domain tak boleh ambil x = 2 dalam soalan ni?</p><p class="b">Cuba ganti x = 2 pada penyebut. Apa jadi?</p><p>Jadi kosong. Patutlah tak tertakrif!</p></div>
<div><h2>Group study melalui <span class="or">WhatsApp</span></h2><p class="nota" style="font-size:19px">Anak tersangkut waktu buat latihan di rumah? Dia boleh terus bertanya dalam group, walaupun di luar waktu kelas.</p></div></div></section>

<section class="n2"><div class="w"><div class="hd"><h2>Apa yang <span class="or">anak anda dapat</span></h2></div>
{kad([('live','Kelas live secara online','Kelas interaktif secara live 3 – 4½ jam setiap minggu.'),('group','Study group melalui WhatsApp','Tempat anak bertanya di luar waktu kelas.'),('buku','Buku modul hardcopy','Modul berstruktur ditulis oleh Guru SBP.'),('main','Rakaman Full HD disediakan','Tonton semula kelas bila-bila masa.'),('naik','Mula dari asas','Mulakan dari asas dengan bimbingan yang teratur.'),('sasar','Focus &amp; consistency'.replace('&amp;','&'),'Bimbingan berfokus untuk hasil yang konsisten.')])}
{btn()}</div></section>

<section class="cerah"><div class="w"><div class="hd"><h2>Learning <span class="or">Portal</span></h2><p>Semua yang anak anda perlukan, dalam satu platform.</p></div><div class="dua">
<div class="skrin portal"><nav aria-label="Contoh menu portal"><b>AddMaths</b><span>Dashboard</span><span>Jadual kelas</span><span>Live kelas (Zoom)</span><span>Latihan tambahan</span><span>Rakaman kelas</span></nav><div class="pi"><div><h3>Selamat datang!</h3><p>Teruskan perjalanan AddMaths kamu.</p></div><div><b>Kelas akan datang</b><p>Isnin, 5:00 – 6:30 petang</p><em>Buka Zoom</em></div></div></div>
{kad([('jadual','Jadual kelas','Lihat jadual kelas mingguan dengan mudah.'),('zoom','Akses Zoom live kelas','Sertai kelas live dengan satu klik sahaja.'),('senarai','Latihan pengukuhan tambahan','Latihan tambahan kepada Buku Modul Hardcopy.'),('main','Rakaman kelas','Tonton rakaman kelas bila-bila masa.')],'senarai')}</div></div></section>

<section><div class="w" style="max-width:860px"><h2>Jadual <span class="or">kelas</span></h2>
<table><tbody><tr><th scope="row">Isnin<small>Kelas Utama</small></th><td>5:00 – 6:30<small>petang</small></td></tr><tr><th scope="row">Selasa<small>Kelas Utama</small></th><td>5:00 – 6:00<small>petang</small></td></tr><tr><th scope="row">Jumaat<small>Ekstra Kelas</small></th><td>5:00 – 6:30<small>petang</small></td></tr></tbody></table>
<p class="nota">Kelas Jumaat ialah <b>kelas ekstra percuma</b>, dilaksanakan hampir setiap minggu.</p><p class="nota">Rakaman HD disediakan bagi setiap kelas. <b>Unlimited replay hingga SPM.</b></p>{btn()}</div></section>

<section class="cerah"><div class="w dua"><img class="buku" src="aset/buku-modul.webp" alt="Buku Modul Matematik Tambahan, AddMaths – Start Now, Tingkatan 4" width="1000" height="1250" loading="lazy">
<div><span class="percuma">Percuma untuk anak anda</span><h2>Buku modul <span class="or">hardcopy</span></h2>
{kad([('lori','Dihantar ke alamat anda','Buku bercetak, bukan fail PDF.'),('buku','Modul utama program','Ikut kurikulum SPM terkini.'),('guru','Ditulis oleh guru pakar','Modul berstruktur daripada guru AddMaths SBP.')],'senarai')}</div></div></section>

<section class="cerah" style="padding-top:0"><div class="w"><div class="hd"><h2>Perancangan program <span class="or">menuju SPM 2027</span></h2><p>Anda boleh nampak apa yang anak anda belajar setiap bulan.</p></div>{pelan_html}</div></section>

<section><div class="w"><div class="hd"><h2>Apa kata <span class="or"><span style="white-space:nowrap">ibu bapa</span> dan pelajar</span></h2></div>{testi_html}{btn()}</div></section>

<section class="n2"><div class="w pkj"><h2>Semua ini <span class="or">untuk RM35 sebulan</span></h2>{bundle_html}</div><div class="harga" id="daftar"><h2>Daftarkan anak anda</h2><p style="font-size:19px;margin-top:10px">Bagi anak anda peluang mula semula AddMaths dengan asas dan kaedah yang betul.</p><p class="rm">RM35</p><p><b style="color:inherit">untuk sebulan.</b> Tiada potongan automatik. Nak sambung bulan depan, buka semula page ini dan bayar lagi.</p>
<ul><li><b>Kelas Asas Bab</b>, baiki asas sebelum masuk bab baru</li><li><b>Kelas Utama</b>, kupasan mendalam setiap topik</li><li><b>Kelas Tutorial</b>, latihan pelbagai aras selepas setiap bab</li><li>Kelas live 3 – 4½ jam seminggu</li><li>Rakaman Full HD, ulang tonton tanpa had</li><li>Buku modul hardcopy dihantar ke rumah</li><li>Group study WhatsApp</li><li>Akses Learning Portal</li></ul><p style="margin-bottom:18px"><b style="color:inherit">Tempat terhad.</b></p>{borang}</div></section>

<section class="cerah"><div class="w faq"><div class="hd"><h2>Soalan lazim</h2></div>{faq_html}
<div class="beli"><h3 style="margin-bottom:18px">Anda masih ada soalan?</h3><a class="btn wa" href="{WA}">Tanya di WhatsApp</a></div></div></section>

<footer><div class="w"><p><b>Idzni Learning and Consultancy</b> (LA0091462-T)</p><p>35, Jalan Elektron U16/87, Denai Alam, 40160 Shah Alam</p><p><a href="tel:+60176913310">017-691 3310</a> · <a href="mailto:admin@idzni.my">admin@idzni.my</a></p><p>Facebook ialah tanda dagangan berdaftar milik pemiliknya. Idzni.my tidak mempunyai sebarang kaitan dengan Facebook.com.</p><p>© 2026 idzni.my</p></div></footer>
"""
JS = """<script>
(function(){
  var kurang=matchMedia('(prefers-reduced-motion:reduce)').matches;
  document.querySelectorAll('.eb .vid').forEach(function(k){
    var v=k.querySelector('video'),b=k.querySelector('button'),henti=kurang;
    v.muted=true;
    v.addEventListener('play',function(){b.textContent='❚❚'});
    v.addEventListener('pause',function(){b.textContent='▶'});
    function main(){var p=v.play();if(p)p.catch(function(){})}
    b.addEventListener('click',function(){if(v.paused){henti=false;main()}else{henti=true;v.pause()}});
    if('IntersectionObserver' in window)new IntersectionObserver(function(e){if(e[0].isIntersecting){if(!henti)main()}else v.pause()},{threshold:.35}).observe(k);
  });
  var t=document.querySelector('.eb .tl');
  if(t&&!kurang){
    var isi=t.querySelector('.isi'),bl=[].slice.call(t.querySelectorAll('.bln')),tunggu=false;
    t.classList.add('gerak');
    var seni=[].slice.call(t.querySelectorAll('.sn'));
    if('IntersectionObserver' in window){var sp=new IntersectionObserver(function(xs){xs.forEach(function(x){x.target.classList.toggle('main',x.isIntersecting)})});seni.forEach(function(x){sp.observe(x)})}
    function kira(){
      tunggu=false;var k=t.getBoundingClientRect(),garis=innerHeight*.72,p=Math.max(0,Math.min(1,(garis-k.top)/k.height));
      isi.style.transform='scaleY('+p+')';
      bl.forEach(function(b){if(b.getBoundingClientRect().top+38<garis)b.classList.add('on')});
    }
    function minta(){if(!tunggu){tunggu=true;requestAnimationFrame(kira)}}
    addEventListener('scroll',minta,{passive:true});addEventListener('resize',minta);kira();
  }
  var wg=document.querySelector('.eb .wa-g');
  if(wg&&!kurang){
    var kd=[].slice.call(wg.children),lebar=matchMedia('(min-width:961px)'),mq=document.createElement('div'),bt=document.createElement('button');
    mq.setAttribute('role','group');mq.setAttribute('aria-label','Testimoni WhatsApp');
    bt.type='button';bt.className='mq-b';bt.textContent='Jeda testimoni';
    bt.addEventListener('click',function(){bt.textContent=mq.classList.toggle('henti')?'Gerakkan testimoni':'Jeda testimoni'});
    function susun(){
      var n=lebar.matches?3:2,lj=[];
      mq.classList.add('mq');mq.classList.toggle('datar',n===2);mq.textContent='';
      for(var i=0;i<n;i++){lj[i]=document.createElement('ul');mq.appendChild(lj[i])}
      kd.forEach(function(k,i){lj[i%n].appendChild(k)});
      lj.forEach(function(u){
        [].slice.call(u.children).forEach(function(k){var c=k.cloneNode(true);c.setAttribute('aria-hidden','true');u.appendChild(c)});
        u.style.setProperty('--t',Math.round((n===3?u.offsetHeight:u.offsetWidth)/2/30)+'s');
      });
    }
    wg.parentNode.replaceChild(mq,wg);mq.parentNode.insertBefore(bt,mq.nextSibling);susun();
    if(lebar.addEventListener)lebar.addEventListener('change',susun);
    if('IntersectionObserver' in window)new IntersectionObserver(function(x){mq.classList.toggle('luar',!x[0].isIntersecting)}).observe(mq);
  }
})();

(function(){var b=document.querySelector('.eb .bdl');if(!b||!('IntersectionObserver' in window))return;b.classList.add('sedia');new IntersectionObserver(function(e,o){if(e[0].isIntersecting){b.classList.add('jalan');o.disconnect()}},{threshold:.35}).observe(b)})();
</script>"""
html = f'<!DOCTYPE html>\n<html lang="ms"><head><meta charset="UTF-8"><title>AddMaths – Start Now | Kelas Online Matematik Tambahan</title>\n<meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex">\n<style>{CSS}</style></head><body><div class="eb">{body}</div>{JS}</body></html>\n'
out = Path(__file__).with_name('draf.html')
out.write_text(html, encoding='utf8', newline='\n')
print(out, len(html), '<img' in html)
