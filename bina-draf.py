"""Bina draf.html untuk AddMaths - Start Now. Kandungan ialah teks HTML dan ikon SVG. Video hanya untuk section masalah (aset/m1 hingga m4, poster WebP).
Isi FORM_URL selepas form BCL dicipta, contoh: https://domain/embed/form/slug"""
from html import escape as e
from pathlib import Path

FORM_URL = ''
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
def btn(t='Daftar sekarang'): return f'<div class="beli"><a class="btn" href="#daftar">{t}</a><p class="kecil"><b>RM35</b> sebulan</p></div>'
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
def bulan(b, xs): return f'<li class="bln"><div class="kd"><h4>{b}</h4>' + ''.join(f'<p><b>{e(a)}</b>' + (f'<span lang="en">{e(c)}</span>' if c else '') + '</p>' for a, c in xs) + '</div></li>'
pelan_html = '<div class="tl"><div class="isi" aria-hidden="true"></div>' + ''.join(f'<div class="fh"><h3>{a}</h3><p>{b}</p></div><ol>{"".join(bulan(*x) for x in c)}</ol>' for a, b, c in pelan) + '</div>'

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
hero_latar = latar('lt-d', 1440, 870, g(1335, 200, parabola, .9) + g(690, 84, sinus, .8) + g(20, 700, segi, .72) + g(500, 846, vektor, .55) + g(1150, 826, kuad, .95) + g(70, 90, dydx, 1.1)
  + fx(190, 74, 'f(x) = ax² + bx + c', 25) + fx(1040, 90, '∫ xⁿ dx', 30, -5) + fx(180, 830, 'a² = b² + c² − 2bc kos A', 23) + fx(50, 430, 'logₐ x', 28, -8) + fx(800, 830, 'Tₙ = arⁿ⁻¹', 26, 4) + fx(1340, 520, 'ⁿCᵣ', 32, 8), 'kg1') \
  + latar('lt-m', 390, 1434, g(326, 100, parabola, .5) + fx(20, 38, 'f(x) = ax² + bx + c', 17) + fx(290, 482, '∫ xⁿ dx', 21, -6) + fx(20, 1412, 'a² = b² + c² − 2bc kos A', 16) + fx(290, 1412, 'Tₙ = arⁿ⁻¹', 17), 'kg2')

# TESTIMONI: semua di bawah ialah CONTOH rekaan untuk susun atur, bukan pelajar sebenar.
# Ganti dengan mesej sebenar (dengan izin pengirim), kemudian tukar True kepada False pada baris itu.
# Untuk guna screenshot sebenar: isi GAMBAR, contoh {'Aina Sofea': 'aset/testi-01.webp'}.
# Selagi ada satu True, label DRAF kekal dan bina-live.py enggan membina versi live.
GAMBAR = {}
testi = [  # nama, siapa, mesej, balasan, masa, contoh?
 ('Aina Sofea', 'Pelajar Tingkatan 4', ['Cikgu, saya dah tengok rakaman bab Fungsi 2 kali 😅', 'Baru faham kenapa kena cari domain dulu'], 'Bagus Aina. Cuba latihan dalam modul pula ya', '9:14 PM', True),
 ('Puan Rohana', 'Ibu pelajar', ['Assalamualaikum cikgu. Buku modul dah sampai petang tadi', 'Kemas, anak saya terus buka bab 1'], 'Waalaikumussalam puan. Terima kasih maklumkan', '6:02 PM', True),
 ('Danish Hakimi', 'Pelajar asrama', ['Saya asrama, tak sempat masuk live', 'Tengok rakaman hujung minggu je. Alhamdulillah boleh ikut'], '', '10:31 AM', True),
 ('Lim Jia Wen', 'Pelajar DLP', ['Teacher, the key terms list really helps', 'Senang nak faham soalan dalam BM dan English'], 'Glad it helps, Jia Wen!', '8:47 PM', True),
 ('Encik Faizal', 'Bapa pelajar', ['Cikgu, anak saya sekarang berani tanya soalan masa kelas', 'Dulu senyap je'], '', '9:55 PM', True),
 ('Nur Iman', 'Pelajar Tingkatan 4', ['Suka kelas asas bab tu', 'Algebra saya memang lemah, jadi tak rasa tertinggal bila masuk bab baru'], 'Itu tujuan dia Iman 👍', '7:20 PM', True),
 ('Kavitha', 'Pelajar Tingkatan 4', ['Tanya dalam group pukul 10 malam pun ada yang tolong jawab 😂', 'Thank you cikgu and semua'], '', '10:12 PM', True),
 ('Puan Salina', 'Ibu pelajar', ['RM35 sebulan memang ringan untuk kami', 'Anak pun belajar dari rumah, tak perlu hantar ambil'], 'Terima kasih puan atas kepercayaan', '1:38 PM', True),
 ('Haziq Irfan', 'Pelajar Tingkatan 4', ['Cikgu buat step satu-satu', 'Janjang yang saya selalu skip tu sekarang boleh buat sendiri'], '', '8:05 PM', True),
 ('Tan Wei Jie', 'Pelajar Tingkatan 4', ['Boleh tanya guna voice terus masa kelas', 'Tak payah taip panjang-panjang'], 'Lagi cepat faham kan', '6:41 PM', True),
 ('Balqis', 'Pelajar Tingkatan 4', ['Modul tu ada contoh dulu baru latihan', 'Jadi bila stuck saya patah balik tengok contoh'], '', '11:03 AM', True),
 ('Puan Mages', 'Ibu pelajar', ['Cikgu, jadual kelas senang nak ikut', 'Setiap Isnin dan Selasa anak dah tahu masa dia'], 'Bagus rutin macam tu puan', '5:26 PM', True)]
ada_contoh = any(t[5] for t in testi)
def kad_testi(n, siapa, msj, balas, masa, contoh):
    tag = '<span class="ctg">Contoh</span>' if contoh else ''
    if n in GAMBAR: return f'<li class="wa-k">{tag}<img src="{GAMBAR[n]}" alt="Testimoni WhatsApp daripada {e(n)}" loading="lazy"></li>'
    b = ''.join(f'<p>{e(m)}<small>{masa}</small></p>' for m in msj) + (f'<p class="b">{e(balas)}<small>{masa}</small></p>' if balas else '')
    return f'<li class="wa-k">{tag}<div class="wa-h"><span aria-hidden="true">{e(n.replace("Puan ", "").replace("Encik ", "")[0])}</span><div><h3>{e(n)}</h3><small>{siapa}</small></div></div><div class="wa-b">{b}</div></li>'
testi_html = ('<p class="slot dr"><b>DRAF:</b> 12 testimoni ini contoh sahaja. Ganti dengan testimoni sebenar sebelum live.</p>' if ada_contoh else '') + '<ul class="wa-g" tabindex="0" aria-label="Testimoni WhatsApp">' + ''.join(kad_testi(*t) for t in testi) + '</ul>'

faq = [
 ('Bagaimana kaedah pengajaran dilaksanakan?', ['Kelas Live dengan komunikasi suara 2 hala. Pelajar boleh bertanya secara voice.', 'Pertanyaan dan perbincangan di luar waktu kelas melalui Group WhatsApp Pelajar.', 'Rakaman Full HD 1080p bagi setiap Kelas Live dimasukkan ke dalam Learning Portal selepas kelas. Boleh ulang tonton tanpa had, dan disimpan hingga tamat SPM 2027.']),
 ('Modul disediakan dalam bentuk hardcopy atau softcopy?', ['Buku hardcopy, dipos ke alamat setiap pelajar. Ditulis dan disusun oleh kumpulan guru pakar AddMaths dari SBP.']),
 ('Bagaimana jika pelajar tidak faham?', ['Bertanya secara voice ketika Kelas Live. Melalui chat juga dibenarkan.', 'Bertanya di Group WhatsApp Pelajar jika di luar waktu kelas.']),
 ('Adakah pelajar asrama sesuai untuk sertai?', ['Sesuai. Sebahagian pelajar kami ialah pelajar asrama, dan rakaman Full HD 1080p disediakan untuk mereka.', 'Tidak faham ketika menonton rakaman? Tanya dalam Group WhatsApp Pelajar. Group ini juga diwujudkan untuk pelajar yang mengikuti program secara rakaman.']),
 ('Adakah pelajar DLP sesuai untuk sertai?', ['Sesuai, kerana AddMaths dan Math 95% bermain dengan nombor. Pelajar hanya perlu tahu beberapa key terms bagi setiap bab.', 'Buku Modul Hardcopy disediakan dalam dual-language, English key terms digunakan ketika kelas, dan ada list of key terms untuk rujukan.']),
 ('Apa kelebihan program ini berbanding program online yang lain?', ['Kelas Live 3 – 4½ jam seminggu, mencukupi untuk subjek berat seperti AddMaths.', 'Pelajar boleh bertanya secara voice semasa kelas, dan dalam WhatsApp Group selepas kelas.', 'Buku Modul Hardcopy disusun oleh guru pakar AddMaths SBP.', 'Rakaman Full HD 1080p boleh diulang tonton pada skrin besar atau projector, tanpa had sehingga SPM 2027.', 'Mengajar semula dari awal, bermula Bab 1 Fungsi pada Sesi September.'])]
faq_html = ''.join(f'<details{" open" if i == 0 else ""}><summary>{e(q)}</summary>{"".join(f"<p>{e(x)}</p>" for x in a)}</details>' for i, (q, a) in enumerate(faq))

masalah = [
 ('m1-asas', 'Pelajar merenung buku latihan yang separuh kosong', 'Asas tak kuat, bab baru dah mula', 'Algebra masih tersangkut, tapi kelas dah masuk topik seterusnya. Makin lama, makin banyak yang tak faham.'),
 ('m2-stuck', 'Pelajar buntu di tengah jalan kira', 'Faham masa cikgu ajar, buntu bila buat sendiri', 'Tengok contoh nampak mudah. Bila soalan diubah sikit, tak tahu nak mula dari mana.'),
 ('m3-malu', 'Pelajar teragak-agak mengangkat tangan di dalam kelas', 'Malu nak tanya dalam kelas', 'Takut soalan nampak bodoh, jadi diam. Balik rumah pula, tiada siapa boleh ditanya.'),
 ('m4-masa', 'Pelajar risau di meja belajar pada waktu malam', 'SPM makin dekat, topik masih bertimbun', 'Nak ulang kaji, tapi tak tahu bab mana dulu. Akhirnya AddMaths ditolak ke esok.')]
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
.eb .kd h4{color:var(--o2);font-size:22px;margin-bottom:10px}.eb .kd p{margin-bottom:8px;line-height:1.4}.eb .kd p:last-child{margin-bottom:0}.eb .kd span{display:block;font-size:16px}
.eb .tl.gerak .bln:not(.on) .kd{opacity:0;transform:translateX(-28px)}.eb .tl.gerak .bln:nth-child(even):not(.on) .kd{transform:translateX(28px)}
.eb .tl.gerak .bln:not(.on):before{background:#fff;box-shadow:0 0 0 3px #b9c6dc;transform:scale(.7)}.eb .tl .bln.on .kd{border-color:var(--o)}
.eb .harga{max-width:600px;margin:0 auto;background:#fff;color:var(--n);border-radius:28px;border-top:12px solid var(--o);padding:clamp(28px,5vw,48px);text-align:center}.eb .harga p{color:var(--t)}.eb .harga .rm{font:800 clamp(72px,11vw,104px)/1 Outfit,sans-serif;color:var(--n);margin:18px 0 4px}
.eb .harga ul{text-align:left;margin:26px 0;border-top:1px solid #dde4f0}.eb .harga li{padding:12px 0;border-bottom:1px solid #dde4f0}
.eb .slot{border:2px dashed #8593b3;border-radius:14px;padding:44px 20px}.eb .harga .slot b{color:var(--n)}
.eb .slot.dr{border-color:var(--o);padding:14px 20px;margin-bottom:28px;text-align:center}
.eb .wa-g{columns:3;column-gap:22px}.eb .wa-k{position:relative;break-inside:avoid;margin-bottom:22px;border-radius:18px;overflow:hidden;background:#efe7dc}
.eb .wa-h{display:flex;gap:12px;align-items:center;background:#0b5d52;color:#fff;padding:12px 16px}.eb .wa-h>span{width:42px;height:42px;border-radius:50%;background:#dfe6ea;color:#0b5d52;font:800 19px/42px Outfit,sans-serif;text-align:center;flex:none}.eb .wa-h h3{font-size:18px}.eb .wa-h small{font-size:15px;color:#d3ebe6}
.eb .wa-b{padding:16px 14px;display:grid;gap:8px}.eb .wa-b p{justify-self:start;max-width:90%;background:#fff;color:#14202b;border-radius:3px 12px 12px;padding:8px 12px;font-size:16px;line-height:1.45}.eb .wa-b p.b{justify-self:end;background:#d9fdd3;border-radius:12px 3px 12px 12px}.eb .wa-b small{display:block;text-align:right;font-size:13px;color:#5b6872}
.eb .ctg{position:absolute;right:12px;top:18px;background:var(--o);color:var(--n);font:700 14px/1 Outfit,sans-serif;padding:7px 10px;border-radius:7px;z-index:1}
.eb .faq{max-width:800px}.eb details{border-bottom:1px solid #cfd8e8;padding:20px 0}.eb summary{cursor:pointer;font:700 21px/1.35 Outfit,sans-serif}.eb details p{margin-top:10px}
.eb .btn.wa{background:#167a34;color:#fff}.eb .btn.wa:hover{background:#0f6128}
.eb footer{border-top:1px solid var(--g);padding:44px 20px;font-size:16px}.eb footer p{margin-bottom:10px}.eb footer a{color:#fff}
@media(max-width:860px){.eb .dua,.eb .tiga{grid-template-columns:1fr}.eb .kad,.eb .hasil{grid-template-columns:1fr 1fr}.eb .langkah li{grid-template-columns:72px 1fr;gap:8px 18px}.eb .langkah li>p{grid-column:2}}
@media(max-width:960px){.eb .wa-g{columns:2}}
@media(max-width:700px){.eb .wa-g{columns:auto;display:flex;gap:14px;overflow-x:auto;scroll-snap-type:x mandatory;margin:0 -20px;padding:0 20px 14px;align-items:flex-start}.eb .wa-k{flex:0 0 84%;scroll-snap-align:center;margin:0}.eb .tl:before,.eb .tl .isi{left:12px}.eb .fh{margin-left:0;text-align:left;padding:12px 22px}.eb .bln,.eb .bln:nth-child(even){width:100%;margin-left:0;padding:0 0 0 42px}.eb .bln+.bln{margin-top:18px}.eb .bln:before,.eb .bln:nth-child(even):before{left:0;right:auto}.eb .tl.gerak .bln:not(.on) .kd{transform:translateX(24px)}}
@media(max-width:700px){.eb .lt-d{display:none}.eb .lt-m{display:block;opacity:.24}}
@media(max-width:560px){.eb .hero{background:var(--n)}.eb .masalah{grid-template-columns:1fr}.eb .kad{grid-template-columns:1fr}.eb .portal{grid-template-columns:1fr}.eb .portal nav span:nth-of-type(n+3){display:none}.eb .btn{display:block;text-align:center}.eb th,.eb td{padding:16px}.eb th{font-size:22px}.eb .papan{grid-template-columns:1fr}.eb .hasil{gap:28px 16px}}
@media(prefers-reduced-motion:reduce){.eb .suara i{animation:none}html{scroll-behavior:auto}}
"""

body = f"""
<section class="hero">{hero_latar}<div class="w"><div class="dua"><div>
<h1>Add<i>Maths</i><br><span class="sk">Start Now</span></h1>
<p class="sub"><b>Kelas Komprehensif Matematik Tambahan.</b> Untuk kuasai AddMaths, wajib perkukuh asas dan praktis konsisten. Platform ini dibina untuk pastikan ianya berlaku.</p>
<a class="btn" href="#daftar">Daftar sekarang</a><p class="kecil">Hanya <b>RM35 sebulan</b></p></div>
<div class="skrin"><span class="lv">LIVE</span><div class="papan"><div><h3>Fungsi</h3><ul><li>Domain</li><li>Julat</li><li>Graf fungsi</li><li>Contoh soalan</li></ul></div>{graf}</div>
<div class="suara"><span aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span>Pelajar boleh bertanya secara voice</div></div></div>
{kad([('live','Live Online Class','Minimum 3 jam seminggu.'),('main','Rakaman Full HD','Ulang kaji bila-bila masa.'),('group','Group Study WhatsApp','Peluang bertanya di luar waktu kelas.')],'tiga')}
</div></section>

<section class="cerah"><div class="w"><div class="hd"><h2>AddMaths susah, atau <span class="or">asasnya yang tertinggal?</span></h2><p>Kalau anda atau anak anda pernah alami salah satu daripada ini, anda tak keseorangan.</p></div>
<ul class="masalah">{masalah_html}</ul>
<p class="titik"><b>Bukan sebab tak pandai.</b> Selalunya cuma perlu mula semula dari asas, dengan masa yang cukup dan tempat untuk bertanya.</p></div></section>

<section class="n2"><div class="w"><div class="hd"><h2>Masa pembelajaran <span class="or">lebih berbanding</span> program lain</h2><p>Sistem berstruktur untuk pastikan pelajar faham dari akar umbi hingga mahir menjawab soalan format peperiksaan.</p></div>
<ol class="langkah">{''.join(f'<li><h3>{a}</h3><p>{b} <b>{c}</b></p></li>' for a, b, c in struktur)}</ol>
{kad([('sasar','Asas kuat','Faham dari akar umbi.'),('naik','Kuasai konsep','Kupasan mendalam setiap topik.'),('senarai','Latih dan kuasai','Soalan pelbagai aras selepas setiap bab.'),('piala','Bersiap SPM','Mahir jawab soalan peperiksaan.')],'hasil')}
</div></section>

<section class="cerah"><div class="w dua"><div><h2>Kelas live online <span class="or"><span style="white-space:nowrap">3 – 4½ jam</span> seminggu</span></h2><p class="nota" style="font-size:19px">Belajar dengan bimbingan, fahami dengan tenang.</p></div>
{kad([('live','Kelas interaktif secara live','Boleh bertanya semasa kelas.'),('main','Rakaman disediakan','Ulang tonton bila-bila masa, sehingga benar-benar faham.')],'senarai')}</div></section>

<section><div class="w dua"><div class="chat"><small>Contoh perbualan</small><p>Cikgu, kenapa domain tak boleh ambil x = 2 dalam soalan ni?</p><p class="b">Cuba ganti x = 2 pada penyebut. Apa jadi?</p><p>Jadi kosong. Patutlah tak tertakrif!</p></div>
<div><h2>Group study melalui <span class="or">WhatsApp</span></h2><p class="nota" style="font-size:19px">Peluang bertanya di luar waktu kelas. Demi membudayakan AddMaths, boleh dipraktis bila-bila masa, di mana sahaja.</p></div></div></section>

<section class="n2"><div class="w"><div class="hd"><h2>Demi <span class="or">impak</span> program</h2></div>
{kad([('live','Kelas live secara online','Kelas interaktif secara live 3 – 4½ jam setiap minggu.'),('group','Study group melalui WhatsApp','Peluang bertanya di luar waktu kelas.'),('buku','Buku modul hardcopy','Modul berstruktur ditulis oleh Guru SBP.'),('main','Rakaman Full HD disediakan','Tonton semula kelas bila-bila masa.'),('naik','Mula dari asas','Mulakan dari asas dengan bimbingan yang teratur.'),('sasar','Focus &amp; consistency'.replace('&amp;','&'),'Bimbingan berfokus untuk hasil yang konsisten.')])}
{btn()}</div></section>

<section class="cerah"><div class="w"><div class="hd"><h2>Learning <span class="or">Portal</span></h2><p>Semua yang kamu perlukan, dalam satu platform.</p></div><div class="dua">
<div class="skrin portal"><nav aria-label="Contoh menu portal"><b>AddMaths</b><span>Dashboard</span><span>Jadual kelas</span><span>Live kelas (Zoom)</span><span>Latihan tambahan</span><span>Rakaman kelas</span></nav><div class="pi"><div><h3>Selamat datang!</h3><p>Teruskan perjalanan AddMaths kamu.</p></div><div><b>Kelas akan datang</b><p>Isnin, 5:00 – 6:30 petang</p><em>Buka Zoom</em></div></div></div>
{kad([('jadual','Jadual kelas','Lihat jadual kelas mingguan dengan mudah.'),('zoom','Akses Zoom live kelas','Sertai kelas live dengan satu klik sahaja.'),('senarai','Latihan pengukuhan tambahan','Latihan tambahan kepada Buku Modul Hardcopy.'),('main','Rakaman kelas','Tonton rakaman kelas bila-bila masa.')],'senarai')}</div></div></section>

<section><div class="w" style="max-width:860px"><h2>Jadual <span class="or">kelas</span></h2>
<table><tbody><tr><th scope="row">Isnin<small>Kelas Utama</small></th><td>5:00 – 6:30<small>petang</small></td></tr><tr><th scope="row">Selasa<small>Kelas Utama</small></th><td>5:00 – 6:00<small>petang</small></td></tr><tr><th scope="row">Jumaat<small>Ekstra Kelas</small></th><td>5:00 – 6:30<small>petang</small></td></tr></tbody></table>
<p class="nota">Kelas Jumaat ialah <b>kelas ekstra percuma</b>, dilaksanakan hampir setiap minggu.</p><p class="nota">Rakaman HD disediakan bagi setiap kelas. <b>Unlimited replay hingga SPM.</b></p>{btn()}</div></section>

<section class="cerah"><div class="w dua"><img class="buku" src="aset/buku-modul.webp" alt="Buku Modul Matematik Tambahan, AddMaths – Start Now, Tingkatan 4" width="1000" height="1250" loading="lazy">
<div><span class="percuma">Percuma buat semua pelajar</span><h2>Buku modul <span class="or">hardcopy</span></h2>
{kad([('lori','Dihantar ke alamat anda','Buku bercetak, bukan fail PDF.'),('buku','Modul utama program','Ikut kurikulum SPM terkini.'),('guru','Ditulis oleh guru pakar','Modul berstruktur daripada guru AddMaths SBP.')],'senarai')}</div></div></section>

<section class="cerah" style="padding-top:0"><div class="w"><div class="hd"><h2>Perancangan program <span class="or">menuju SPM 2027</span></h2><p>Mula semula, kali ini dengan asas yang betul.</p></div>{pelan_html}</div></section>

<section><div class="w"><div class="hd"><h2>Apa kata <span class="or">pelajar dan ibu bapa</span></h2></div>{testi_html}{btn()}</div></section>

<section class="n2" id="daftar"><div class="harga"><h2>Daftar sekarang</h2><p style="font-size:19px;margin-top:10px">Kita mula semula dengan asas, kaedah, matlamat dan mentaliti yang betul.</p><p class="rm">RM35</p><p><b style="color:inherit">sebulan</b>, program berterusan hingga SPM</p>
<ul><li>Kelas live 3 – 4½ jam seminggu</li><li>Rakaman Full HD, ulang tonton tanpa had</li><li>Buku modul hardcopy dihantar ke rumah</li><li>Group study WhatsApp</li><li>Akses Learning Portal</li></ul><p style="margin-bottom:18px"><b style="color:inherit">Tempat terhad.</b></p>{borang}</div></section>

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
    function kira(){
      tunggu=false;var k=t.getBoundingClientRect(),garis=innerHeight*.72,p=Math.max(0,Math.min(1,(garis-k.top)/k.height));
      isi.style.transform='scaleY('+p+')';
      bl.forEach(function(b){if(b.getBoundingClientRect().top+38<garis)b.classList.add('on')});
    }
    function minta(){if(!tunggu){tunggu=true;requestAnimationFrame(kira)}}
    addEventListener('scroll',minta,{passive:true});addEventListener('resize',minta);kira();
  }
})();
</script>"""
html = f'<!DOCTYPE html>\n<html lang="ms"><head><meta charset="UTF-8"><title>AddMaths – Start Now | Kelas Online Matematik Tambahan</title>\n<meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex">\n<style>{CSS}</style></head><body><div class="eb">{body}</div>{JS}</body></html>\n'
out = Path(__file__).with_name('draf.html')
out.write_text(html, encoding='utf8', newline='\n')
print(out, len(html), '<img' in html)
