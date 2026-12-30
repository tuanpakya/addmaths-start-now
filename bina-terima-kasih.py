# Page selepas bayaran berjaya. Jalankan: python -X utf8 bina-terima-kasih.py
from pathlib import Path
from urllib.parse import quote
WA_SOKONGAN = '601154272790'   # nombor WhatsApp support; tukar di sini
def wa(t): return f'https://wa.me/{WA_SOKONGAN}?text={quote(t)}'
DAFTAR = wa('Salam, saya dah bayar Kelas Online AddMaths – Start Now.\n\nNama ibu/bapa:\nNama anak:\nSekolah:\nNo. WhatsApp anak:\nAlamat pos buku modul:')
BANTU = wa('Salam, saya dah bayar Kelas Online AddMaths – Start Now dan perlukan bantuan.\n\nNama:\nEmel semasa bayar:\nMasalah:')
html = f'''<!DOCTYPE html>
<html lang="ms"><head><meta charset="UTF-8"><title>Terima kasih | AddMaths – Start Now</title>
<meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Kaushan+Script&family=Outfit:wght@700;800&family=Quicksand:wght@500;600;700&display=swap">
<style>
*{{box-sizing:border-box}}body,h1,h2,p,ol,table{{margin:0;padding:0}}
body{{font:600 18px/1.6 Quicksand,system-ui,sans-serif;color:#061a3d;background:#fff}}
h1,h2{{font-family:Outfit,system-ui,sans-serif;font-weight:800;line-height:1.14;letter-spacing:-.015em;text-wrap:balance}}
a:focus-visible{{outline:3px solid #ffa514;outline-offset:3px}}
.atas{{background:#061a3d;color:#fff;padding:clamp(40px,6vw,76px) 20px}}.atas p{{color:#c6d3ec;font-size:20px;max-width:30em}}.atas p b{{color:#fff}}
.dua{{max-width:1060px;margin:0 auto;display:grid;grid-template-columns:1.15fr 1fr;gap:clamp(28px,5vw,64px);align-items:center}}
.sah{{display:inline-flex;gap:10px;align-items:center;color:#fff;font-weight:700}}.sah svg{{width:34px;height:34px;flex:none}}.sah path{{stroke-dasharray:1;animation:lukis .6s .3s ease-out both}}@keyframes lukis{{from{{stroke-dashoffset:1}}to{{stroke-dashoffset:0}}}}
h1{{font-size:clamp(38px,5.400vw,62px);margin:18px 0 16px}}h1 span{{color:#ffa514}}
.gb{{background:#ffa514;border-radius:28px;padding:clamp(22px,3vw,38px)}}.gb img{{display:block;width:100%;height:auto}}
main{{max-width:1100px;margin:0 auto;padding:clamp(40px,5vw,64px) 20px 80px}}main>h2{{font-size:clamp(30px,3.600vw,42px)}}
ol{{list-style:none}}li{{display:grid;grid-template-columns:56px 1fr 290px;gap:22px;align-items:center;padding:34px 0;border-bottom:1px solid #d5deee}}
.no{{width:56px;height:56px;border-radius:50%;background:#ffa514;font:800 25px/56px Outfit,sans-serif;text-align:center}}
li h2{{font-size:25px;margin-bottom:6px}}li p{{color:#3b4a68}}
.btn{{display:block;background:#ffa514;color:#061a3d;font:800 19px/1.3 Outfit,system-ui,sans-serif;padding:18px;border-radius:14px;text-align:center;text-decoration:none;transition:background-color .2s}}.btn:hover{{background:#ffb84a}}.btn.g{{background:#061a3d;color:#fff}}.btn.g:hover{{background:#0c2856}}
table{{border-collapse:collapse;width:100%;font-size:17px}}th,td{{text-align:left;padding:8px 0;border-bottom:1px solid #d5deee}}tr:last-child>*{{border:0}}td{{text-align:right;white-space:nowrap}}small{{display:block;font-size:15px;font-weight:600;color:#3b4a68}}
.akhir{{margin-top:46px;font-size:20px}}.akhir span{{font:400 34px/1.3 "Kaushan Script",cursive;color:#c44100}}
@media(max-width:800px){{.dua{{grid-template-columns:1fr}}.gb{{max-width:420px}}li{{grid-template-columns:44px 1fr;gap:14px;align-items:start}}li>:nth-child(3){{grid-column:1/-1}}.no{{width:44px;height:44px;font-size:20px;line-height:44px}}}}
@media(prefers-reduced-motion:reduce){{.sah path{{animation:none}}}}
</style></head><body>
<header class="atas"><div class="dua"><div><p class="sah"><svg viewBox="0 0 34 34" aria-hidden="true"><circle cx="17" cy="17" r="17" fill="#1d7d35"/><path d="m9.500 17.500 5 5 10-11" pathLength="1" fill="none" stroke="#fff" stroke-width="3.500" stroke-linecap="round" stroke-linejoin="round"/></svg>Pembayaran berjaya</p>
<h1>Terima kasih! Anak anda <span>dah berdaftar</span></h1><p>Yuran sebulan <b>Kelas Online AddMaths – Start Now</b> sudah diterima. Tinggal satu perkara lagi: hantar alamat supaya buku modul boleh dipos.</p></div>
<div class="gb"><img src="aset/mock-buku.webp" alt="Buku modul Matematik Tambahan dan kotak penghantaran" width="900" height="712"></div></div></header>
<main><h2>Apa yang perlu dibuat sekarang</h2><ol>
<li><span class="no" aria-hidden="true">1</span><div><h2>Hantar alamat dan nombor anak</h2><p>Mesej sudah siap ditulis. Isi butiran, kemudian tekan hantar.</p></div><a class="btn" href="{DAFTAR}" target="_blank" rel="noopener">Hantar melalui WhatsApp</a></li>
<li><span class="no" aria-hidden="true">2</span><div><h2>Tunggu jemputan group WhatsApp</h2><p>Kami masukkan anak ke dalam group study. Link Zoom dan akses Learning Portal dihantar di situ.</p></div></li>
<li><span class="no" aria-hidden="true">3</span><div><h2>Simpan jadual kelas</h2><p>Terlepas kelas? Rakaman disediakan untuk ditonton semula.</p></div><table><tbody><tr><th scope="row">Isnin<small>Kelas Utama</small></th><td>5:00 – 6:30 petang</td></tr><tr><th scope="row">Selasa<small>Kelas Utama</small></th><td>5:00 – 6:00 petang</td></tr><tr><th scope="row">Jumaat<small>Ekstra Kelas</small></th><td>5:00 – 6:30 petang</td></tr></tbody></table></li>
<li><span class="no" aria-hidden="true">4</span><div><h2>Ada masalah?</h2><p>WhatsApp kami dan sertakan resit bayaran anda.</p></div><a class="btn g" href="{BANTU}" target="_blank" rel="noopener">Minta bantuan</a></li>
</ol><p class="akhir">Jumpa dalam kelas,<br><span>AddMaths – Start Now</span></p></main></body></html>
'''
out = Path(__file__).with_name('terima-kasih.html'); out.write_text(html, encoding='utf8', newline='\n'); print(out, len(html))

# Versi untuk Custom HTML BCL (mini site): CSS berskop pada .tk, gambar melalui jsDelivr
import re
SHA = '6f7af45c68bf276d35e9c577e71b1ab56c524359'
css = re.search(r'<style>(.*?)</style>', html, re.S)[1].strip()
badan = re.search(r'<body>(.*)</body>', html, re.S)[1].replace('src="aset/', f'src="https://cdn.jsdelivr.net/gh/tuanpakya/addmaths-start-now@{SHA}/aset/')
def skop(c):
    out = []
    for blok in re.findall(r'@keyframes[^{]+\{(?:[^{}]*\{[^{}]*\})*[^{}]*\}|@media[^{]+\{(?:[^{}]*\{[^{}]*\})*[^{}]*\}|[^{}@]+\{[^{}]*\}', c):
        if blok.startswith('@keyframes'): out.append(blok); continue
        if blok.startswith('@media'):
            kepala, isi = blok.split('{', 1); out.append(kepala + '{' + skop(isi[:-1]) + '}'); continue
        sel, isi = blok.split('{', 1)
        sel = ','.join('.tk' if x.strip() == 'body' else '.tk ' + x.strip() for x in sel.split(','))
        out.append(sel + '{' + isi)
    return ''.join(out)
bcl = ('<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Kaushan+Script&family=Outfit:wght@700;800&family=Quicksand:wght@500;600;700&display=swap">\n<style>'
  + skop(css) + '.tk{text-align:left}</style>\n<div class="tk">' + badan.strip() + '</div>\n')
o2 = Path(__file__).with_name('terima-kasih-bcl.html'); o2.write_text(bcl, encoding='utf8', newline='\n'); print(o2, len(bcl))
