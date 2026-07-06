"""
SongWriter Studio — Universal Engine v2 (AI-First)
Built by: RHIE

Architecture:
1. Try DeepSeek AI for full generation (lyrics, chords, style, cover art)
2. On failure → fallback to static lyric banks (SongWriterEngine)
3. On double failure → fallback to generic FALLBACK_LYRICS
"""

import random
import sys

# ── Fix encoding ──
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8', errors='replace')

from genre_catalog import get_genre_data, ALL_GENRES, GENRE_CATALOG
from lyric_banks import get_lyric_bank, has_language_content, get_supported_languages, FALLBACK_NAMES, FALLBACK_LYRICS, LANGUAGE_FALLBACK, LANGUAGE_NAMES
from ai_generator import AIGenerator

MOODS = [
    "Sendu (Patah Hati)",
    "Semangat (Goyang Terus)",
    "Romantis (Asmara)",
    "Satire (Menyindir)",
    "Spiritual (Religi)",
]

# Voice types
VOICE_TYPES = ["Soprano", "Mezzo-soprano", "Alto", "Tenor", "Baritone", "Bass"]

# Voice age groups
VOICE_AGES = ["Anak-anak", "Remaja", "Dewasa"]


class SongWriterEngine:
    """Mesin serba bisa untuk semua genre musik, multi-bahasa.
    
    AI-first: tries DeepSeek API, falls back to static banks.
    """

    def __init__(self, genre="Pop", mood="Sendu (Patah Hati)", subgenre=None,
                 tema_kustom="", gender="female", language="indonesian",
                 voice_type="Soprano", voice_age="Dewasa", api_key=""):
        self.genre_name = genre
        self.mood_key = mood
        self.subgenre = subgenre
        self.tema_kustom = tema_kustom
        self.gender = gender
        self.language = language
        self.voice_type = voice_type
        self.voice_age = voice_age
        self.api_key = api_key

        # AI generator (Gemini)
        self.ai = AIGenerator(api_key)

        # Mood tag
        if "Sendu" in mood: self.mood_tag = "sendu"
        elif "Semangat" in mood: self.mood_tag = "semangat"
        elif "Romantis" in mood: self.mood_tag = "romantis"
        elif "Satire" in mood: self.mood_tag = "satire"
        elif "Spiritual" in mood: self.mood_tag = "spiritual"
        else: self.mood_tag = "sendu"

        # Genre data for fallback
        self.genre_data = get_genre_data(genre, mood)
        self.available_langs = self._resolve_language()
        self.bank = get_lyric_bank(genre, mood, self.available_langs)

    def _resolve_language(self):
        lang = self.language
        langs = get_supported_languages(self.genre_name)
        if lang in langs: return lang
        fallbacks = LANGUAGE_FALLBACK.get(lang, ["indonesian", "english"])
        for fb in fallbacks:
            if fb in langs: return fb
        if langs: return langs[0]
        return "indonesian"

    def generate(self):
        """Main generate method: AI first, then fallback.
        
        Returns dict with keys:
            title, key, tempo, progression, voice_type,
            lyrics_with_chords, suno_style, dreamina_positive, dreamina_negative,
            is_ai_generated (bool),
            ai_error (str, only present if AI was attempted and failed)
        """
        # Attempt AI generation
        if self.ai.is_available():
            try:
                result = self.ai.generate_song(
                    genre=self.genre_name,
                    subgenre=self.subgenre or "",
                    mood=self.mood_key,
                    language=self.language,
                    gender=self.gender,
                    voice_type=self.voice_type,
                    voice_age=self.voice_age,
                    theme=self.tema_kustom,
                )
                if result is None:
                    print("[Engine] AI returned None, using fallback")
                    result = self._generate_fallback()
                    result["ai_error"] = "AI returned empty response"
                    return result
                result["is_ai_generated"] = True
                return result
            except Exception as e:
                print(f"[Engine] AI generation failed: {e}")
                result = self._generate_fallback()
                result["ai_error"] = str(e)
                return result

        result = self._generate_fallback()
        result["ai_error"] = ""  # No AI attempted
        return result

    def _generate_fallback(self):
        """Fallback using static lyric banks."""
        # Generate title
        judul = self._generate_judul()

        # Generate lyrics with inline chords
        lyrics = self._generate_lyrics_fallback(judul)

        # Generate style (list format)
        style = self._generate_suno_style_fallback(judul)

        # Generate dreamina prompts
        dreamina_pos, dreamina_neg = self._generate_dreamina_fallback(judul)

        # Get key and tempo from genre data
        key = self._get_typical_key()
        tempo = self._get_tempo()
        prog = self._get_chord_progression()

        # Generate hashtags for fallback
        hashtags = self._generate_hashtags_fallback(genre_name=self.genre_name, mood=self.mood_key, language=self.available_langs, title=judul)

        return {
            "title": judul,
            "key": key,
            "tempo": tempo,
            "progression": prog,
            "voice_type": self.voice_type,
            "lyrics_with_chords": lyrics,
            "suno_style": style,
            "dreamina_positive": dreamina_pos,
            "dreamina_negative": dreamina_neg,
            "hashtags": hashtags,
            "is_ai_generated": False,
        }


    def _generate_hashtags_fallback(self, genre_name, mood, language, title=""):
        """Generate hashtags for fallback mode based on genre, mood, language."""
        import re
        tags = []
        
        # Genre-based tags
        genre_map = {
            "pop": ["Pop", "PopMusic", "PopSong"],
            "rock": ["Rock", "RockMusic", "RockBand"],
            "hiphop": ["HipHop", "Rap", "HipHopMusic"],
            "rnb": ["RnB", "RnBMusic", "SoulMusic"],
            "jazz": ["Jazz", "JazzMusic", "SmoothJazz"],
            "ballad": ["Ballad", "LoveSong", "PopBallad"],
            "dangdut": ["Dangdut", "DangdutMusic", "IndonesianMusic"],
            "edm": ["EDM", "ElectronicMusic", "DanceMusic"],
            "folk": ["Folk", "FolkMusic", "AcousticFolk"],
            "acoustic": ["Acoustic", "AcousticMusic", "Unplugged"],
            "indie": ["Indie", "IndieMusic", "IndiePop"],
            "reggae": ["Reggae", "ReggaeMusic", "IslandVibes"],
            "country": ["Country", "CountryMusic", "Nashville"],
            "latin": ["Latin", "LatinMusic", "LatinPop"],
            "rnb_alternative": ["AlternativeRnB", "NeoSoul", "IndieRnB"],
        }
        g = genre_name.lower().replace(" ", "").replace("-", "")
        tags.extend(genre_map.get(g, ["Music", "Song", "OriginalMusic"]))
        
        # Mood-based tags
        mood_map = {
            "sendu": ["SadSong", "Melancholy", "Heartbreak"],
            "semangat": ["Motivational", "Uplifting", "Energy"],
            "romantis": ["LoveSong", "Romantic", "Valentine"],
            "satire": ["Satire", "Funny", "Comedy"],
            "spiritual": ["Worship", "Faith", "Blessed"],
            "sedih": ["SadSong", "Emotional", "Heartbreak"],
            "bahagia": ["HappySong", "GoodVibes", "Joyful"],
            "marah": ["Angry", "Rage", "Fierce"],
            "tenang": ["Chill", "Relaxing", "Peaceful"],
            "nostalgia": ["Nostalgic", "Throwback", "Classic"],
        }
        ml = mood.lower()
        for mk, mv in mood_map.items():
            if mk in ml:
                tags.extend(mv)
                break
        else:
            tags.extend(["Music", "Song", "Vibes"])
        
        # Language tag
        lang_map = {
            "indonesian": ["IndonesianMusic", "IndoMusic", "MusikIndo"],
            "english": ["EnglishSong", "USMusic", "UKMusic"],
            "japanese": ["JPop", "JapaneseMusic", "AnimeMusic"],
            "korean": ["KPop", "KoreanMusic", "KoreanPop"],
            "spanish": ["LatinMusic", "SpanishSong", "MusicaEnEspanol"],
            "arabic": ["ArabicMusic", "ArabicSong", "MiddleEastern"],
            "hindi": ["Bollywood", "HindiSong", "IndianMusic"],
            "mandarin": ["CPop", "ChineseMusic", "MandarinPop"],
            "thai": ["TPop", "ThaiMusic", "ThaiPop"],
            "portuguese": ["BrazilianMusic", "PortugueseSong", "MPB"],
        }
        lang = language.lower() if language else "indonesian"
        tags.extend(lang_map.get(lang, ["Music", "Song"]))
        
        # Universal tags
        tags.extend(["NewMusic", "OriginalSong", "FreshMusic"])
        
        # Deduplicate (case-insensitive)
        seen = set()
        unique_tags = []
        for t in tags:
            key = t.lower()
            if key not in seen:
                seen.add(key)
                unique_tags.append(t)
        
        # Limit to 15 hashtags
        result_tags = unique_tags[:15]
        
        # Format as hashtag string
        hashtag_str = " ".join(f"#{t}" for t in result_tags)
        
        # Add title-based hashtag if available
        if title:
            clean_title = re.sub(r'[^a-zA-Z0-9\s]', '', title).strip()
            words = clean_title.split()
            if words and len(words[0]) > 2:
                hashtag_str += f" #{''.join(w.capitalize() for w in words[:3])}"
        
        return hashtag_str

    def _random(self, items):
        return random.choice(items) if items else ""

    def _get_typical_key(self):
        keys = self.genre_data.get("typical_keys", {})
        return self._random(keys.get(self.mood_key, ["C major", "G major", "A minor"]))

    def _get_tempo(self):
        tempos = self.genre_data.get("tempo_ranges", {})
        return self._random(tempos.get(self.mood_key, ["80 BPM", "90 BPM", "100 BPM"]))

    def _get_chord_progression(self):
        chords_data = self.genre_data.get("chord_progressions", {})
        return self._random(chords_data.get(self.mood_key, ["C - G - Am - F"]))

    def _get_instruments(self):
        return self.genre_data.get("instruments", ["piano", "gitar", "bass", "drum"])

    def _get_bank_item(self, key):
        bank_data = self.bank.get(key, {})
        lang = self.available_langs
        fallbacks = LANGUAGE_FALLBACK.get(lang, ["indonesian", "english"])

        item = self._try_get_lang_item(bank_data, lang)
        if item: return item

        for fb_lang in fallbacks:
            item = self._try_get_lang_item(bank_data, fb_lang)
            if item: return item

        for any_lang in bank_data:
            item = self._try_get_lang_item(bank_data, any_lang)
            if item: return item

        fallback_section = FALLBACK_LYRICS.get(key, {})
        for try_lang in [lang] + fallbacks + list(fallback_section.keys()):
            if try_lang in fallback_section:
                item = self._try_get_lang_item(fallback_section, try_lang)
                if item: return item

        return ""

    def _try_get_lang_item(self, bank_data, lang):
        if lang not in bank_data:
            return None
        data = bank_data[lang]
        if isinstance(data, list) and data:
            return self._random(data)
        if isinstance(data, dict):
            if self.mood_key in data and data[self.mood_key]:
                return self._random(data[self.mood_key])
            for mood_items in data.values():
                if mood_items:
                    return self._random(mood_items)
        return None

    def _generate_judul(self):
        nama_dict = self.bank.get("nama_lagu", {})
        lang = self.available_langs
        fallbacks = LANGUAGE_FALLBACK.get(lang, ["indonesian", "english"])

        for try_lang in [lang] + fallbacks + list(nama_dict.keys()):
            if try_lang in nama_dict:
                data = nama_dict[try_lang]
                if isinstance(data, list) and data:
                    return self._random(data)
                if isinstance(data, dict):
                    if self.mood_key in data and data[self.mood_key]:
                        return self._random(data[self.mood_key])
                    for items in data.values():
                        if items:
                            return self._random(items)

        for fb_lang_key in [lang] + fallbacks + list(FALLBACK_NAMES.keys()):
            if fb_lang_key in FALLBACK_NAMES:
                data = FALLBACK_NAMES[fb_lang_key]
                if self.mood_key in data and data[self.mood_key]:
                    return self._random(data[self.mood_key])
                for items in data.values():
                    if items:
                        return self._random(items)
        return "Song of the Heart"

    def _generate_lyrics_fallback(self, judul):
        """Generate lyrics with inline chords for fallback mode."""
        pembuka = self._get_bank_item("verse1")
        verse2 = self._get_bank_item("verse2")
        reff = self._get_bank_item("reff")
        bridge = self._get_bank_item("bridge") if random.random() < 0.8 else None
        breakdown = self._get_bank_item("breakdown")
        outro = self._get_bank_item("outro") or "*(Fading out...)*"

        chord_prog = self._get_chord_progression()
        chords_list = [c.strip() for c in chord_prog.split("-")]

        def apply_chords(text_lines, chords):
            """Apply chord progression to lyric lines."""
            if not text_lines:
                return ""
            lines = text_lines.split("\n")
            result = []
            for i, line in enumerate(lines):
                if line.strip():
                    ch = chords[i % len(chords)]
                    result.append(f"{ch}")
                    result.append(line)
                else:
                    result.append("")
            return "\n".join(result)

        parts = []

        # Verse 1
        parts.append("[VERSE 1]")
        parts.append(apply_chords(pembuka, chords_list))

        if verse2:
            parts.append("")
            parts.append("[VERSE 2]")
            parts.append(apply_chords(verse2, chords_list))

        # Pre-chorus
        pre = self._generate_pre_reff()
        if pre:
            parts.append("")
            parts.append("[PRECHORUS]")
            parts.append(apply_chords(pre, chords_list))

        # Chorus
        parts.append("")
        parts.append("[CHORUS]")
        parts.append(apply_chords(reff, chords_list))

        # Bridge
        if bridge:
            parts.append("")
            parts.append("[BRIDGE]")
            parts.append(apply_chords(bridge, chords_list))

        # Breakdown
        if breakdown:
            parts.append("")
            parts.append("[BREAKDOWN]")
            parts.append(apply_chords(breakdown, chords_list))

        # Chorus final
        parts.append("")
        parts.append("[CHORUS - Final]")
        parts.append(apply_chords(reff, chords_list))

        # Outro
        parts.append("")
        parts.append("[OUTRO]")
        parts.append(apply_chords(outro, chords_list))

        return "\n".join(parts)

    def _generate_pre_reff(self):
        lang = self.available_langs
        en = {
            "Sendu (Patah Hati)": ["And when I realize...\nYou're never coming back\nI accept all of this\nWith a heavy heart..."],
            "Semangat (Goyang Terus)": ["And now the time has come!\nLet's show the world!\nNever doubt!\nWe can do this!"],
            "Romantis (Asmara)": ["And when I look into your eyes...\nThe world just stops\nThere's only you and me\nIn this beautiful love..."],
            "Satire (Menyindir)": ["Do they even realize...\nOr are they choosing to be blind\nBehind all the stories\nThere's a hidden truth..."],
            "Spiritual (Religi)": ["Oh Most Gracious, Most Merciful...\nWe seek Your forgiveness\nGuide us to Your path\nThe straight and blessed way..."],
        }
        idn = {
            "Sendu (Patah Hati)": ["Dan saat kusadari...\nKau takkan pernah kembali\nKuterima semua ini\nDengan hati yang pilu..."],
            "Semangat (Goyang Terus)": ["Dan kini saatnya tiba!\nKita buktikan pada dunia!\nJangan ada yang ragu!\nKita bisa melakukannya!"],
            "Romantis (Asmara)": ["Dan saat kupandang matamu...\nDunia terasa berhenti\nHanya ada kau dan aku\nDalam indahnya cinta..."],
            "Satire (Menyindir)": ["Apakah mereka sadar...\nAtau memang sengaja buta\nDi balik semua cerita\nAda kebenaran yang tersembunyi..."],
            "Spiritual (Religi)": ["Ya Rahman, Ya Rahim...\nKami memohon ampunan-Mu\nBimbing kami ke jalan-Mu\nYang lurus dan diridhoi..."],
        }
        jv = {
            "Sendu (Patah Hati)": ["Lan nalika tak sadar...\nKoe ora bakal bali maneh\nTak trimo kabeh iki\nKanthi ati kang loro..."],
            "Semangat (Goyang Terus)": ["Lan saiki wayahe teka!\nAyo kita buktikno!\nOjo wedi!\nKabeh pasti iso!"],
        }
        sd = {
            "Sendu (Patah Hati)": ["Jeung nalika kuring sadar...\nAnjeun moal balik deui\nKuring narima kabéh ieu\nKalawan haté nu perih..."],
            "Semangat (Goyang Terus)": ["Jeung ayeuna waktuna!\nUrang buktikeun ka dunya!\nTong sieun!\nUrang pasti bisa!"],
        }
        if lang == "english": pool = en
        elif lang == "javanese": pool = jv
        elif lang == "sundanese": pool = sd
        else: pool = idn
        return self._random(pool.get(self.mood_key, pool.get("Sendu (Patah Hati)", ["..."])))

    def _generate_suno_style_fallback(self, judul):
        """Generate Suno style in list format."""
        key = self._get_typical_key()
        tempo = self._get_tempo()
        instrumen = self._get_instruments()[:5]

        style_data = self.genre_data.get("style_keywords", {})
        vibe = self._random(style_data.get(self.mood_key, ["musical"]))

        vocal_style_data = self.genre_data.get("vocal_style", {})
        vokal_style = vocal_style_data.get(self.mood_key, "vokal ekspresif") if vocal_style_data else "vokal ekspresif"

        gender_map = {"female": "Female Vocalist", "male": "Male Vocalist", "duet": "Male-Female Duet"}
        vokal = gender_map.get(self.gender, "Female Vocalist")
        subgenre_text = f", {self.subgenre}" if self.subgenre else ""

        return (
            f"• Genre: {self.genre_name}{subgenre_text}\n"
            f"• Mood: {self.mood_key}\n"
            f"• Tempo: {tempo}\n"
            f"• Key: {key}\n"
            f"• Vibe: {vibe}\n"
            f"• Vocal Style: {vokal_style}\n"
            f"• Vocalist: {vokal} ({self.voice_type})\n"
            f"• Instruments: {', '.join(instrumen)}\n"
            f"• Production: Warm reverb, spacious mix, emotional delivery\n"
            f"• Energy: {'High' if 'Semangat' in self.mood_key else 'Medium' if 'Romantis' in self.mood_key else 'Low to Medium'}"
        )

    def _generate_dreamina_fallback(self, judul):
        """Generate Dreamina prompts for fallback mode."""
        visual_data = self.genre_data.get("visual_aesthetic", {})
        visual = visual_data.get(self.mood_key, {})
        if not visual:
            visual = {"scene": f"musical cover art for {self.genre_name}", "colors": "artistic", "lighting": "dramatic", "style": "professional"}
        genre_text = self.genre_name.replace("/", " ")

        pos = (
            f"Professional {genre_text} music single cover for song '{judul}', "
            f"{visual.get('scene', 'musical scene')}, "
            f"color palette: {visual.get('colors', 'artistic colors')}, "
            f"lighting: {visual.get('lighting', 'dramatic lighting')}, "
            f"style: {visual.get('style', 'professional photography')}, "
            f"album cover art, high quality, 4k, text area at top, "
            f"{genre_text} aesthetic, cinematic composition, professional photography"
        )
        neg = "blurry, low quality, distorted, ugly, deformed, worst quality, watermark, text, signature, oversaturated, messy composition"
        return pos, neg
