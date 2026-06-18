# 🎵 SongWriter Studio — by Raka "Si Goyang" Pratama

**Aplikasi pembantu penulisan lagu multi-genre dengan GUI modern.**
Bisa generate lirik, chord guitar, style prompt Suno AI, dan prompt Dreamina untuk cover art.

## ✨ Fitur Lengkap

| Fitur | Deskripsi |
|-------|-----------|
| 🎸 **16+ Genre** | Pop, Rock, Dangdut, Hip-Hop, EDM, R&B, Jazz, dan masih banyak lagi! |
| 🎭 **5 Mood Universal** | Sendu, Semangat, Romantis, Satire, Spiritual |
| 📝 **Generator Lirik** | Lirik lengkap: Verse, Chorus, Bridge, Breakdown, Outro |
| 🎸 **Chord Gitar** | Progression + diagram ASCII untuk gitar |
| 🎚️ **Suno Style Prompt** | Prompt siap copy-paste untuk Suno AI |
| 🎨 **Dreamina Prompt** | Positive & negative prompt untuk cover art |
| 📋 **Copy Satu Klik** | Semua output bisa langsung di-copy ke clipboard |

## 📦 Download

Aplikasi **portable .exe** siap pakai (tanpa perlu install Python):

➡️ **[Download SongWriterStudio.exe](file:///d:/SUNO%20MUSIC/dangdut_workshop/dist/SongWriterStudio.exe)** (~50 MB)

Cukup download dan jalankan! Works on Windows 10/11.

## 🚀 Cara Pakai (Source Code)

```bash
# 1. Masuk ke folder
cd "d:/SUNO MUSIC/dangdut_workshop"

# 2. Install dependencies
pip install -r requirements.txt

# 3. Jalankan
python main.py
```

## 🎯 Cara Pakai Aplikasi

1. **Pilih Genre** — Dari Pop sampai Metal, semua ada!
2. **Pilih Sub-Genre** — Biar makin spesifik (opsional)
3. **Pilih Mood** — Suasana hati yang ingin dituangkan
4. **Pilih Vokalis** — Wanita, Pria, atau Duet
5. **Klik 🔥 GENERATE MAHAKARYA!**
6. **Lihat hasil di tab:**
   - 📝 **LYRICS** — Lirik lengkap
   - 🎸 **CHORDS** — Progression + diagram guitar
   - 🎚️ **SUNO STYLE** — Prompt untuk Suno
   - 🎨 **COVER ART** — Prompt untuk Dreamina
   - 📋 **ALL OUTPUT** — Semua dalam satu halaman
7. **Copy** dengan satu klik!

## 🎵 Daftar Genre

| # | Genre | Sub-Genre |
|---|-------|-----------|
| 1 | **Dangdut** | Koplo, Melayu, Rock, House, Gamelan |
| 2 | **Pop** | Indonesia, Barat, Ballad, Rock |
| 3 | **Rock** | Klasik, Punk, Alternative, Hard Rock |
| 4 | **Hip-Hop / Rap** | Old School, Trap, Rap Indo, Boom Bap |
| 5 | **EDM / Dance** | House, Trance, Dubstep, Future Bass |
| 6 | **R&B / Soul** | Modern, Soul Klasik, Neo-Soul |
| 7 | **Jazz** | Smooth, Bebop, Fusion, Cool |
| 8 | Country | Pop Country, Bluegrass |
| 9 | Folk / Akustik | Folk Indo, Indie Folk |
| 10 | Reggae / Ska | Reggae, Ska, Dancehall |
| 11 | Blues | Delta, Blues Rock |
| 12 | Metal | Heavy, Symphonic, Death |
| 13 | K-Pop / J-Pop | K-Pop, J-Pop, City Pop |
| 14 | Indie / Alternative | Indie Rock, Shoegaze, Dream Pop |
| 15 | Religi / Spiritual | Qasidah, Gospel, Nasheed |
| 16 | Fusion / Etnik | Gamelan Fusion, Latin, Samba |

## 🎸 Contoh Output Chord

```
SongWriter Studio akan menghasilkan chord progression seperti:

    Am - F - C - G
    (dengan diagram ASCII tiap chord)

    Contoh diagram chord Am:
    e|---0---
    B|---1---
    G|---2---
    D|---2---
    A|---0---
    E|-------
```

## ⚙️ Build .exe Sendiri

```bash
pip install pyinstaller
pyinstaller --onefile --windowed --name "SongWriterStudio" ^
    --add-data "genre_catalog.py;." ^
    --add-data "lyric_banks.py;." ^
    --add-data "universal_engine.py;." ^
    --hidden-import customtkinter ^
    --hidden-import pyperclip ^
    --exclude-module PyQt5 ^
    main.py
```

Hasil `.exe` ada di folder `dist/`.

## 👨‍🎤 Tentang Creator

> **Raka "Si Goyang" Pratama** — Maestro Musik dengan 20+ tahun pengalaman.
> "Every song is a world. Every melody is a story."

## 📄 Lisensi

MIT — Bebas dipakai, dikembangkan, disebarluaskan.
Yang penting berkarya terus! 🔥
