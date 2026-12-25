# Alih Aksara Jawi

Kode sumber situs **[aksara.terus.in/jawi](https://aksara.terus.in/jawi/)**: alat gratis untuk menulis bahasa Melayu dan Indonesia dengan huruf Jawi (Arab-Melayu).

- **Alih aksara**: ubah tulisan Latin ke huruf Jawi, ditulis dari kanan ke kiri. Ejaan mengikuti pedoman umum ejaan Jawi, tanpa baris (harakat). Arahkan kursor ke sebuah kata untuk melihat alasan ejaannya. Kata umum dan kata serapan Arab diambil dari kamus kecil.
- **Gambar**: jadikan tulisan Jawi gambar untuk media sosial.
- **Dokumen**: tulis dokumen berhuruf Jawi, sisipkan gambar, lalu cetak atau simpan PDF.
- **Peribahasa**: peribahasa Melayu dan Gurindam Dua Belas karya Raja Ali Haji.
- **Tabel huruf**: huruf Arab yang dipakai, enam huruf khas Jawi (چ ڠ ڤ ݢ ڽ ۏ), contoh ejaan, dan tanda baca.

Huruf Jawi ditampilkan dengan font Noto Naskh Arabic.

## Cara kerja

Situs ini hanya berisi HTML, CSS, dan JavaScript biasa. Mesin alih aksara ada di `transliterasi.js` (`AksaraJawi.alihAksara(teks)`, `AksaraJawi.analisis(teks)` untuk ejaan per kata beserta keterangannya). Aturannya: alif untuk a di suku kata terbuka kedua dari belakang, pepet tidak ditulis, i/é dengan ya, u/o dengan wau, k akhir dengan qaf, hamzah untuk vokal berurutan, kata ulang dengan ٢, dan awalan *di-* serta akhiran ditulis bersambung. Ejaan Jawi banyak yang tetap (bukan aturan), jadi sebagian kata bisa berbeda dari kamus.

`index.html` dibangun oleh `_alat/buat-jawi.py` dari halaman [Alih Aksara Jawa](https://github.com/mahessassin/jawa), dan `dokumen/index.html` oleh `_alat/buat-dokumen.py` dari halaman Dokumen [Alih Aksara Kawi](https://github.com/mahessassin/kawi); ubah skrip itu, jangan berkas HTML-nya langsung. Semua pengolahan teks terjadi di browser pengguna.

## Lisensi

- **Kode program**: MIT
- **Materi dan tulisan**: CC BY-NC-SA 4.0
- **Font**: SIL Open Font License 1.1

Rinciannya ada di [LICENSE](LICENSE).

Dibuat oleh **Mahesa Muhammad Elba**.
