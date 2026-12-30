#!/usr/bin/env python3
# Membangun halaman Belajar huruf Jawi (belajar/index.html dan belajar/<slug>/index.html)
# dari isi pelajaran di _alat/belajar/NN-slug.html.
#
# Format berkas isi:
#   kunci: nilai            (satu per baris: slug, nama, judul, deskripsi, ajarkan, h1, lead, ringkas, label)
#   === isi                 (HTML di dalam <main>, sebelum navigasi pelajaran)
#   === skrip               (JavaScript latihan, opsional)
import os, re, json, glob, html

AKAR = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
SUMBER = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'belajar')
SITUS = 'https://aksara.terus.in/jawi'


def baca(p):
    teks = open(p, encoding='utf-8').read()
    kepala, _, sisa = teks.partition('\n=== isi\n')
    isi, _, skrip = sisa.partition('\n=== skrip\n')
    d = {}
    for baris in kepala.strip().splitlines():
        k, _, v = baris.partition(':')
        d[k.strip()] = v.strip()
    d['isi'] = isi.strip('\n')
    d['skrip'] = skrip.strip('\n')
    return d


PEL = [baca(p) for p in sorted(glob.glob(os.path.join(SUMBER, '[0-9][0-9]-*.html')))]
for i, p in enumerate(PEL):
    p['no'] = i + 1
N = len(PEL)
import subprocess
TERIMA = subprocess.run(['node', '-e', 'process.stdout.write(require(process.argv[1]).alihAksara("Terima kasih"))', os.path.join(AKAR, 'transliterasi.js')], capture_output=True, text=True).stdout
assert TERIMA
polos = lambda s: html.unescape(re.sub(r'<[^>]+>', '', s))


def nav(naik, aktif_daftar):
    cur = ' aria-current="page"' if aktif_daftar else ' aria-current="true"'
    return f'''  <nav class="atas" aria-label="Utama">
    <a class="merek" href="{naik}"><span class="aks" aria-hidden="true">ج</span>Alih aksara Jawi</a>
    <button type="button" class="burger" aria-expanded="false" aria-controls="menu-utama" aria-label="Buka menu"><svg width="22" height="22" viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path class="garis-buka" d="M4 7h16M4 12h16M4 17h16"/><path class="garis-tutup" d="M6 6l12 12M18 6 6 18"/></svg></button>
    <ul id="menu-utama">
      <li class="teks"><a href="{naik}#gambar">Gambar</a></li>
      <li class="teks"><a href="{naik}#ungkapan">Peribahasa</a></li>
      <li class="teks"><a href="{naik}dokumen/">Dokumen</a></li>
      <li class="teks"><a href="{naik}belajar/"{cur}>Belajar</a></li>
      <li class="teks"><a href="{naik}../jawa/">Aksara Jawa</a></li>
      <li><a class="unduh" href="{naik}#alat">Buka alat</a></li>
    </ul>
  </nav>'''


def kaki(naik):
    return f'''<footer><div class="wrap sempit">
  <span class="aks" lang="ms-Arab" dir="rtl">{TERIMA}</span>
  Bagian dari <a href="{naik}">Alih aksara Jawi</a>, dibuat oleh <a href="https://github.com/mahessassin">Mahesa Muhammad Elba</a>. Huruf Jawi ditampilkan dengan font <a href="https://fonts.google.com/noto/specimen/Noto+Naskh+Arabic">Noto Naskh Arabic</a> (SIL Open Font License 1.1).
</div></footer>'''


def kepala_html(judul, deskripsi, url, og_judul, og_desk, jenis, naik, ld):
    return f'''<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(judul, quote=False)}</title>
<meta name="description" content="{html.escape(deskripsi)}">
<meta name="author" content="Mahesa Muhammad Elba">
<link rel="canonical" href="{url}">
<meta name="robots" content="index, follow, max-image-preview:large">
<meta name="theme-color" content="#eef0e2" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#16180e" media="(prefers-color-scheme: dark)">
<link rel="icon" type="image/png" sizes="32x32" href="{naik}ikon/favicon-32.png">
<link rel="apple-touch-icon" href="{naik}ikon/apple-touch-icon.png">
<meta property="og:type" content="{jenis}">
<meta property="og:site_name" content="aksara.terus.in">
<meta property="og:locale" content="id_ID">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{html.escape(og_judul)}">
<meta property="og:description" content="{html.escape(og_desk)}">
<meta property="og:image" content="{SITUS}/og.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="preload" href="{naik}fonts/NotoNaskhArabic-VF.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;1,400;1,500&family=Plus+Jakarta+Sans:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{'' if naik == '../' else '../'}belajar.css">
<script type="application/ld+json">
{json.dumps(ld, ensure_ascii=False, indent=1)}
</script>
<script src="/alat/tema.js"></script>
</head>
<body>
'''


KURSUS = f'{SITUS}/belajar/#kursus'
PENULIS = {"@type": "Person", "@id": "https://aksara.terus.in/#mahesa", "name": "Mahesa Muhammad Elba"}

# ---------- Halaman pelajaran ----------
for p in PEL:
    no, slug = p['no'], p['slug']
    url = f'{SITUS}/belajar/{slug}/'
    naik = '../../'
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "LearningResource", "@id": url + '#pelajaran', "name": polos(p['nama_panjang']), "description": p['deskripsi'],
         "url": url, "inLanguage": "id", "learningResourceType": "Pelajaran", "educationalLevel": "Pemula",
         "teaches": p['ajarkan'], "position": no, "isAccessibleForFree": True, "author": PENULIS, "isPartOf": {"@id": KURSUS}},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Alih aksara Jawi", "item": f'{SITUS}/'},
            {"@type": "ListItem", "position": 2, "name": "Belajar huruf Jawi", "item": f'{SITUS}/belajar/'},
            {"@type": "ListItem", "position": 3, "name": polos(p['nama'])}]}]}
    sebelum = PEL[no - 2] if no > 1 else None
    sesudah = PEL[no] if no < N else None
    pager = '  <nav class="pager" aria-label="Pelajaran">\n'
    pager += (f'    <a href="../{sebelum["slug"]}/"><small>← Pelajaran {no - 1}</small>{sebelum["nama"]}</a>\n' if sebelum
              else '    <a href="../"><small>← Daftar</small>Semua pelajaran</a>\n')
    pager += (f'    <a class="kanan" href="../{sesudah["slug"]}/"><small>Pelajaran {no + 1} →</small>{sesudah["nama"]}</a>\n' if sesudah
              else '    <a class="kanan" href="../"><small>Selesai →</small>Kembali ke daftar pelajaran</a>\n')
    pager += '  </nav>'
    h = kepala_html(f'{polos(p["judul"])} · Belajar Huruf Jawi', p['deskripsi'], url, polos(p['nama_panjang']),
                    f'Pelajaran {no} belajar huruf Jawi, dengan contoh kata dan latihan interaktif.', 'article', naik, ld)
    h += f'''
<header><div class="wrap">
{nav(naik, False)}
  <p class="jejak"><a href="../">Belajar huruf Jawi</a> › Pelajaran {no}</p>
  <p class="kicker"><span class="aks" aria-hidden="true" data-aks="belajar"></span> Pelajaran {no} dari {N}</p>
  <h1>{p['h1']}</h1>
  <p class="lead">{p['lead']}</p>
</div></header>

<main><div class="wrap sempit">

{p['isi']}

{pager}

</div></main>

{kaki(naik)}

<script src="../../transliterasi.js"></script>
<script src="../belajar.js"></script>
'''
    if p['skrip']:
        h += f'<script>\n{{\n{p["skrip"]}\n}}\n</script>\n'
    h += '</body>\n</html>\n'
    os.makedirs(os.path.join(AKAR, 'belajar', slug), exist_ok=True)
    open(os.path.join(AKAR, 'belajar', slug, 'index.html'), 'w', encoding='utf-8').write(h)

# ---------- Daftar pelajaran ----------
url = f'{SITUS}/belajar/'
naik = '../'
ld = {"@context": "https://schema.org", "@graph": [
    {"@type": "Course", "@id": KURSUS, "name": "Belajar huruf Jawi dari dasar",
     "description": "Pelajaran gratis membaca dan menulis huruf Jawi (Arab-Melayu): huruf Arab dan enam huruf khas Jawi, vokal alif, ya, dan wau, aturan alif dan qaf, imbuhan dan kata ulang, sampai membaca peribahasa Melayu, dengan latihan interaktif.",
     "url": url, "inLanguage": "id", "educationalLevel": "Pemula", "isAccessibleForFree": True,
     "provider": {**PENULIS, "url": f'{SITUS}/'},
     "hasPart": [{"@type": "LearningResource", "name": polos(p['nama_panjang']), "url": f'{SITUS}/belajar/{p["slug"]}/', "position": p['no']} for p in PEL]},
    {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Alih aksara Jawi", "item": f'{SITUS}/'},
        {"@type": "ListItem", "position": 2, "name": "Belajar huruf Jawi"}]}]}
h = kepala_html('Belajar Huruf Jawi (Arab-Melayu) dari Dasar: Huruf, Vokal, Ejaan, dan Latihan Gratis',
                f'Belajar membaca dan menulis huruf Jawi (Arab-Melayu, Arab Pegon Melayu) dari dasar: huruf Arab dan enam huruf khas Jawi, vokal, aturan alif, imbuhan, sampai membaca peribahasa Melayu. {N} pelajaran gratis dengan contoh dan latihan interaktif.',
                url, 'Belajar huruf Jawi dari dasar', 'Pelajaran gratis huruf Jawi (Arab-Melayu) dengan contoh dan latihan interaktif.', 'website', naik, ld)
butir = '\n'.join(
    f'      <li><a href="{p["slug"]}/"><span class="no">{p["no"]}</span><span><b>{p["nama"]}{(" <span class=" + chr(34) + "aks" + chr(34) + " data-aks=" + chr(34) + p["label"] + chr(34) + "></span>") if p.get("label") else ""}</b><small>{p["ringkas"]}</small></span><span class="label">Mulai</span></a></li>'
    for p in PEL)
h += f"""
<header><div class="wrap">
{nav(naik, True)}
  <p class="kicker"><span class="aks" aria-hidden="true" data-aks="jawi"></span> Pelajaran gratis</p>
  <h1>Belajar huruf <i>Jawi</i></h1>
  <p class="lead">Huruf Arab untuk bahasa Melayu, dari Aceh sampai Patani. Dari mengenal <i>alif ba ta</i> sampai membaca peribahasa. Setiap pelajaran singkat, disertai contoh kata dan <b>latihan yang langsung diperiksa</b>.</p>
</div></header>

<main><div class="wrap sempit">

  <section>
    <h2>Sebelum mulai</h2>
    <p><b>Huruf Jawi</b>, juga disebut <b>Arab-Melayu</b>, adalah huruf Arab yang disesuaikan untuk bahasa Melayu. Selama berabad-abad, hikayat, surat raja, dan kitab di dunia Melayu ditulis dengan huruf ini. Kini Jawi masih diajarkan di Malaysia, Brunei, dan sebagian daerah Melayu di Indonesia.</p>
    <p>Berbeda dengan aksara Nusantara lain, Jawi bukan aksara silabis tetapi <b>abjad</b>: setiap huruf mewakili konsonan, dan vokal hanya sebagian ditulis dengan huruf <i>alif</i>, <i>ya</i>, dan <i>wau</i>. Tulisannya dibaca <b>dari kanan ke kiri</b>, dan huruf-hurufnya bersambung.</p>
    <div class="catatan">
      <p><b>Tentang ejaan.</b> Pelajaran ini mengikuti aturan umum ejaan Jawi bahasa Melayu yang juga dipakai alat alih aksara, tanpa harakat (tanda baris). Seperti di alat, <i>e</i> berarti e pepet dan <i>é</i> berarti e taling. Contoh katanya dari bahasa Melayu dan bahasa Indonesia.</p>
    </div>
  </section>

  <section>
    <h2>Daftar pelajaran</h2>
    <ol class="daftar">
{butir}
    </ol>
    <div class="catatan"><p><b>Ingin menulis lebih panjang?</b> Pakai <a href="../dokumen/">Dokumen Jawi</a>: tulis dalam huruf Latin, tulisan Jawinya langsung jadi di kertas dan bisa dicetak atau disimpan sebagai PDF.</p></div>
  </section>

  <section>
    <div class="coba">
      <p><b>Sudah tahu dasarnya?</b> Langsung ubah tulisan Latin ke huruf Jawi, lengkap dengan uraian tiap suku kata.</p>
      <a class="tombol" href="../#alat">Buka alat alih aksara →</a>
    </div>
  </section>

</div></main>

{kaki(naik)}

<script src="../transliterasi.js"></script>
<script src="belajar.js"></script>
</body>
</html>
"""
open(os.path.join(AKAR, 'belajar', 'index.html'), 'w', encoding='utf-8').write(h)
print('selesai:', N, 'pelajaran')

# Penanda versi berkas bersama (hindari cache lama)
import sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import versi; versi.pasang()
