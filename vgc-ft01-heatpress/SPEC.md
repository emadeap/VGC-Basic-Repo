# SPEC — VGC-FT01 · Motion Ad · Baju Heat Press untuk Family Day

GOAL:    AJK/HR syarikat rasa "eh, ini memang kami" (lelah revisi design baju) dan sedar ada cara lebih mudah:
         serahkan design, terus cetak heat press, semua sedondon.
OUTPUT:  HyperFrames, 1080 x 1920 (9:16), 30 fps
TIME:    30.0 s x 30 = 900 frames. Tiada VO (tiada rakaman diberi) — text-led, muzik + SFX dijana dengan kod.
FLOW:    Hook (S1) → Persoalan (S2–S4) → Penerangan (S5) → Contoh (S6) → Takeaway (S7)

LOOK (tema SEMENTARA — tiada aset jenama diberi):
  ground masalah  #E9ECEF (kelabu sejuk, rata, tiada gradient)
  ground soalan   #FF5A1F (oren "haba")
  ground solusi   #0F5C63 (teal gelap) — dunia selepas "Serahkan design pada kami"
  ink             #15171C ; putih #FFFFFF ; aksen = oren #FF5A1F (satu perkataan bermakna setiap syot)
  display         Archivo Black 92–112 px, tracking -1%; body Inter 700/900 36–64 px
  medium          vinyl/flat print: bentuk rata, garis luar ink 6 px, bayang sentuh 0.18 opacity, tiada glow
OBJECTS: baju-T (siluet jelas: kolar, lengan, badan) · logo generik syarikat (bulatan oren + bintang) ·
         bubble chat kumpulan · kad draf kertas · cop merah "Masih tak siap." · kad ID AJK bertali ·
         mesin heat press clamshell (3D Three.js: tapak, platen bawah, plat panas atas, engsel, pemegang oren)
MOTION:  masuk expo.out / power4.out 0.4–0.8 s; keluar power3.in 40–50% lebih pendek;
         kamera power2.inOut; punch-in = potongan skala terus 100→108–112%; reset ke 100% pada idea baharu.
         spring hanya pada saiz/posisi (logo membesar, kad ID berayun), tidak pada opacity/warna.
SHOTS (masa output):
  S1 0.0–4.2   hook: "Family day bulan depan." sudah tertulis di frame 0; marker oren; baju kosong naik;
               "Design baju… siapa buat?" + "?" dicop di dada baju. Push perlahan 100→106%.
  S2 4.2–10.6  revisi: 3 bubble chat. Logo membesar (punch 110%) → warna baju bertukar 3 kali → fon tajuk
               bertukar seperti mesin slot (push 100→108%). Keluar: whip ke kiri.
  S3 10.6–14.2 "Draf ke-7.": 7 kad draf diedar, kaunter 1→7; cop "Masih tak siap." hentak + gegar, punch 110%; dip.
  S4 14.2–17.2 soalan: tanah oren, "Kenapa AJK kena jadi designer?" perkataan demi perkataan; kad ID AJK digantung pada pin & berayun dari sisi.
  S5 17.2–21.8 solusi: bulatan teal (iris) banjiri oren. Draf bertaburan berkumpul → satu kad bersih.
               "Serahkan design pada kami." → "Moden. Terkini." (design moden tercetak) → "Design termasuk dalam pakej." (meterai ✓).
  S6 21.8–25.4 contoh 3D: heat press Three.js tutup → wap → buka; baju kini bercetak. Kamera dolly & rapat pada baju.
               "Siap design, terus cetak." → "Heat press. Terus jadi baju."
  S7 25.4–30.0 takeaway: zoom-out dari satu baju ke barisan orang berbaju sama. "Semua pakai, semua sedondon." →
               "Satu syarikat. / Satu family day. / Satu design." (Satu design. dalam oren), tahan ≥2 s.
SOUND:   bed asal 120 BPM: S1–S3 jarang (pluck + hi-hat), S4 hampir senyap (drone rendah), muzik "terbuka" penuh
         pada S5 apabila solusi muncul. SFX: pop (bubble, meterai), whoosh (whip/peralihan), hentakan (cop),
         tik (fon/kad), thunk + desis wap (heat press), riser → impak pada "Satu design.".
BANNED:  void gelap; glow/neon/partikel hiasan; gradient ungu/biru; kad kaca; semua elemen fade+slide-up;
         tajuk bergerak selepas mendarat; logo di penjuru; zoom berayun berterusan; avatar/penceramah palsu;
         fakta/harga/testimoni rekaan; menukar wording skrip.
SAFE:    semua teks dalam x 120–888 / y 288–1248 (x ≤ 780 di bawah y 840) — zon selamat TikTok/Reels/Shorts.
QA:      satu frame setiap scene + frame peralihan utama; ejaan tepat ikut skrip; teks tidak bertindih/terkeluar.

NOTA v1: aksen pada latar teal = kotak oren + teks ink (kontras); tajuk dalam x 150–870. Masa S2 dipendekkan 0.4 s supaya S7 cukup ≥2 s.
