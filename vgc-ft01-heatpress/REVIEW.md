# REVIEW — VGC-FT01 · Storyboard v1 (frame sahaja, belum ada MP4)

Status: **menunggu kelulusan frame v1**. Tiada video dirender/di-encode.

## Pilihan kreatif
- 100% motion ad, text-led (tiada VO diberi). Skrip pengguna dikekalkan perkataan demi perkataan.
- Flow Awareness–Edutainment: Hook (S1) → Persoalan (S2–S4) → Penerangan (S5) → Contoh 3D heat press (S6) → Takeaway (S7).
- Tema SEMENTARA (tiada aset jenama dalam folder Drive): kelabu #E9ECEF (masalah), oren #FF5A1F (soalan/aksen), teal #0F5C63 (solusi), ink #15171C. Font bundled Archivo Black + Inter.
- Logo bintang + design "FAMILY DAY" = ilustrasi contoh, dilabel "Contoh design" di S5. Tiada logo/jenama sebenar, harga atau testimoni.
- 3D sebenar hanya di S6 (Three.js: geometri, bahan, cahaya, bayang, kamera dolly) dipacu timeline HyperFrames; scene lain 2D (SVG/HTML/GSAP).
- Punch-in potongan terus pada: logo membesar (S2, 112%), cop "Masih tak siap." (S3, 110%), "Moden." (S5, 110%), "Satu design." (S7, 105%). Push perlahan S1/S2/S4.
- Transisi: whip (S2→S3), dip cut (S3→S4), iris teal (S4→S5), zoom-through kad (S5→S6), potongan terus ke zoom-out (S6→S7).

## Diperiksa
- `hyperframes check`: ok (0 error). 1 amaran disimpan: kad AJK menyentuh tajuk sekejap (~0.1 s) semasa berayun masuk di 15.25 s.
- 23 snapshot sebenar dari komposisi dilihat satu per satu (ejaan, safe area, pertindihan teks).
- Audio: fail WAV dijana (numpy) — hanya diukur dari segi tahap puncak semasa penjanaan; **belum didengar**, belum dimix/dirender.

## Belum disahkan (perlu MP4)
- Kelancaran motion, pacing sebenar, sync SFX, loudness akhir, tiada clipping dalam mix.
- Paparan dalam app TikTok/Reels/Shorts.

## Preview MP4 v1 (selepas kelulusan storyboard v1)
- Fail: renders/VGC-FT01_heatpress_preview_v1.mp4 — H.264 1080×1920, 30 fps, 900 frame, 30.000 s; AAC 48 kHz stereo; 8.2 MB.
- Decode penuh tanpa ralat (ffmpeg). Frame sampel dari MP4 sepadan dengan storyboard v1.
- Audio v2: "Exceeding Expectations – Experia" (media-start 14.86 s → drop tepat pada 17.2 s), direndahkan di S4; 29 SFX Epidemic Sound dari folder Drive + 1 desis wap procedural (tiada bunyi wap dalam folder).
- Diukur (tidak didengar): −17.0 LUFS bersepadu, puncak −1.0 dBFS, LRA 4.6 LU, tiada senyap > 0.3 s.
- Belum: pas dengar manusia, semakan dalam app TikTok/Reels/Shorts, lesen Epidemic Sound untuk penggunaan komersial (perlu langganan aktif pengguna).
