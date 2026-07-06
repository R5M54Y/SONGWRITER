"""
SongWriter Studio — AI Generator (OpenRouter API via OpenAI-compatible endpoint)
Built by: RHIE
"""
import os
import json
import re
import time
import random
import sys

# ── Force UTF-8 for stdout/stderr ──
os.environ.setdefault("PYTHONIOENCODING", "utf-8")
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8', errors='replace')

from openai import OpenAI

# ── Configuration ──
OPENROUTER_API_URL = "https://openrouter.ai/api/v1"
# Use DeepSeek Chat free model on OpenRouter (20 RPM, 200 RPD, no credit card)
OPENROUTER_MODEL = "deepseek/deepseek-chat"
MAX_RETRIES = 2
TIMEOUT_SECONDS = 120
INITIAL_DELAY_SECONDS = 1.0
RETRY_DELAY_BASE = 4

# ── System Prompt ──

SYSTEM_PROMPT = """You are an expert songwriter, music producer, and cover art director with decades of experience across ALL music genres worldwide.

Your task is to create COMPLETE, ORIGINAL song packages. Every song must be 100% original — no existing songs, no plagiarism.

You must ALWAYS respond in the EXACT structured format below. Never add extra commentary.

OUTPUT FORMAT:
---TITLE---
[Song title in the requested language]

---KEY---
[Musical key, e.g. A minor, C major]

---TEMPO---
[Exact BPM, e.g. 72 BPM]

---PROGRESSION---
[Chord progression, e.g. Am - F - C - G]

---VOICE_TYPE---
[Voice type recommendation based on song mood]

---CHORDS---
[Chord progression line 1]
[Chord progression line 2]
[Chord progression line 3]
(Just the chords, without lyric lines)

---LYRICS---
[VERSE1]
[Am] First lyric line with [F] chords inline
[G] Second line with [C] embedded chords

[VERSE2]
[Am] Next verse with [F] chord markers
[G] Embedded directly in [C] the text

[PRECHORUS]
[Am] Pre-chorus with [F] inline chords
[G] Leading to the [C] chorus

[CHORUS]
[Am] Chorus lyric [F] with chords
[G] Embedded in the [C] text

[BRIDGE]
[Am] Bridge section [F] with chords
[G] All inline within [C] brackets

[OUTRO]
[Am] Outro lyrics [F] with chords
[G] Inline format [C]

---SUNO_STYLE---
* Genre: [main genre], Subgenre: [subgenre]
* Mood: [primary mood], [secondary mood]
* Tempo: [BPM]
* Key: [key]
* Vocal Style: [detailed vocal description with voice type]
* Vocalist: [language] [gender]  (e.g. Indonesian Female, English Male)
* Vocal Age: [age group — e.g. Anak-anak, Remaja, or Dewasa]
* Instruments: [instrument list, comma separated]
* Production: [production style, reverb, etc]
* Energy: [energy level description]
* Influences: [similar artists or influences]

---DREAMINA---
[Comprehensive positive prompt for Dreamina cover art, 100-150 words]

---DREAMINA_NEGATIVE---
[All negative prompt elements, comma separated]

IMPORTANT RULES:
1. Lyrics MUST be in the requested language
2. Put chords INLINE in lyrics within ---LYRICS--- section (e.g., [Am] I hear the wind [F] blowing)
3. Also provide a separate ---CHORDS--- section with just chord progressions (no lyrics)
4. Always write 2-3 verses, 1 pre-chorus, 1 chorus, 1 bridge, 1 outro
5. The song must feel COMPLETE and PROFESSIONAL
6. Dreamina prompt must be EXTREMELY DETAILED
7. Suno Style must be in bullet-point LIST format
8. Title must NOT have any quotes around it — just plain text

CHORD PLACEMENT RULES (critical for musical accuracy):
9. Each chord change MUST happen on a strong beat (downbeat) — align [Chord] right before the word/syllable where the harmony changes
10. One chord per measure/line minimum; change chords mid-line when the harmony shifts (e.g., [Am] I hear the wind [F] blowing)
11. The FIRST chord of a verse should be the tonic (I) — e.g., in C major, start with [C]
12. Verses: typically I → vi → IV → V or I → V → vi → IV
13. Pre-chorus: build tension with V or IV chords, often ends on dominant (V)
14. Chorus: usually starts on I or IV, stronger cadence, ends on V → I resolution
15. Bridge: explores outside chords (ii, iii, vi, bVII), creates contrast
16. End each major section (verse/chorus) with a cadence — V → I for full resolution
17. Place [Chord] at the NATURAL STRESS POINT — where a musician would actually strum the chord change
18. Adjust progression to genre: Pop/Dance → I-V-vi-IV, Rock → I-IV-V, Ballad → I-vi-IV-V, EDM → vi-IV-I-V, Blues → I7-IV7-V7, Dangdut → Am-G-F-G
19. Generate a ---HASHTAGS--- section with 15-20 relevant hashtags for social media platforms (TikTok, Instagram, YouTube, Twitter). Include: genre tags, mood tags, language-specific tags, trending tags, and viral-friendly tags. Format as a single block with hashtags separated by newlines, each starting with #. Group them into tiers:
    TIER 1 (high reach): broad genre + mood hashtags (e.g., #PopMusic #SadSong #NewMusic2026)
    TIER 2 (niche): subgenre + language + culture hashtags (e.g., #IndonesianPop #DangdutRemix #LaguIndonesia)
    TIER 3 (viral): trending + engagement hashtags (e.g., #FYP #ViralMusic #SongWriter)"""


class AIGenerator:
    """Generate complete song packages using OpenRouter API (DeepSeek free model)."""

    def __init__(self, api_key=None):
        self.api_key = api_key or os.environ.get("OPENROUTER_API_KEY", "")
        self.client = None
        if self.api_key:
            self.client = OpenAI(
                api_key=self.api_key,
                base_url=OPENROUTER_API_URL,
            )

    def is_available(self):
        """Check if API is configured."""
        return bool(self.api_key) and self.client is not None

    def generate_song(self, genre, subgenre, mood, language, gender, voice_type, voice_age="Dewasa", theme=""):
        """
        Generate a complete song package via OpenRouter API.
        Raises RuntimeError on failure.
        """
        if not self.is_available():
            raise RuntimeError("No API key configured")

        user_prompt = self._build_prompt(
            genre, subgenre, mood, language, gender, voice_type, voice_age, theme
        )

        last_error = None
        time.sleep(INITIAL_DELAY_SECONDS)

        for attempt in range(MAX_RETRIES + 1):
            try:
                response = self.client.chat.completions.create(
                    model=OPENROUTER_MODEL,
                    messages=[
                        {"role": "system", "content": SYSTEM_PROMPT},
                        {"role": "user", "content": user_prompt},
                    ],
                    temperature=0.8,
                    max_tokens=4096,
                    timeout=TIMEOUT_SECONDS,
                )
                content = response.choices[0].message.content
                if content:
                    parsed = self._parse_response(content)
                    if parsed:
                        return parsed
                    else:
                        last_error = "Failed to parse AI response"
                else:
                    last_error = "Empty response from AI"

            except Exception as e:
                last_error = str(e)
                if attempt < MAX_RETRIES:
                    delay = (RETRY_DELAY_BASE * (2 ** attempt)) + random.uniform(0, 3)
                    # Sanitize error for safe printing
                    safe = last_error.encode('ascii', 'replace').decode('ascii')
                    print(f"[OpenRouter] Attempt {attempt+1} failed, retrying in {delay:.0f}s: {safe[:120]}")
                    time.sleep(delay)
                    continue

        # Sanitize before raising
        last_error = last_error.encode('ascii', 'replace').decode('ascii')
        err_msg = f"[OpenRouter] Failed after {MAX_RETRIES + 1} attempts: {last_error}"
        safe_msg = err_msg.encode('ascii', 'replace').decode('ascii')
        print(safe_msg)
        raise RuntimeError(last_error)

    def _build_prompt(self, genre, subgenre, mood, language, gender, voice_type, voice_age, theme):
        """Build the user prompt for the AI."""
        lang_map = {
            "english": "English", "spanish": "Spanish", "french": "French",
            "korean": "Korean", "japanese": "Japanese", "indonesian": "Indonesian",
            "javanese": "Javanese", "sundanese": "Sundanese", "malay": "Malay",
            "thai": "Thai", "vietnamese": "Vietnamese", "hindi": "Hindi",
            "punjabi": "Punjabi", "arabic": "Arabic", "turkish": "Turkish",
            "portuguese": "Portuguese", "german": "German", "russian": "Russian",
            "italian": "Italian", "dutch": "Dutch", "swedish": "Swedish",
            "norwegian": "Norwegian", "finnish": "Finnish", "polish": "Polish",
            "greek": "Greek", "latin": "Latin"
        }

        voice_type_descriptions = {
            "soprano": "high-pitched female voice, bright and agile",
            "mezzo-soprano": "medium female voice, warm and rich",
            "alto": "low female voice, deep and full",
            "tenor": "high male voice, powerful and bright",
            "baritone": "medium male voice, warm and versatile",
            "bass": "low male voice, deep and resonant"
        }

        mood_descriptions = {
            "Sendu (Patah Hati)": "heartbreaking, melancholic, emotional, about lost love and heartbreak",
            "Semangat (Goyang Terus)": "energetic, upbeat, motivational, high-energy party vibe",
            "Romantis (Asmara)": "romantic, tender, love-filled, sweet and warm",
            "Satire (Menyindir)": "sarcastic, critical, thought-provoking, social commentary",
            "Spiritual (Religi)": "spiritual, religious, reflective, peaceful and contemplative"
        }

        genre_text = genre
        if subgenre and subgenre.strip():
            genre_text = f"{genre} ({subgenre})"

        mood_text = mood_descriptions.get(mood, mood)
        lang_text = lang_map.get(language, language)
        voice_desc = voice_type_descriptions.get(voice_type.lower(), voice_type)
        if gender == "duet":
            gender_text = f"{lang_text} Male-Female Duet"
        else:
            gender_text = f"{lang_text} {gender.capitalize()} vocalist"
        age_text = {"Anak-anak": "young child's voice, bright and innocent", "Remaja": "teenage voice, fresh and energetic", "Dewasa": "adult voice, mature and experienced"}.get(voice_age, voice_age)

        prompt = f"""Create a COMPLETE original {genre_text} song.

Genre: {genre}
Subgenre: {subgenre if subgenre else 'None (general)'}
Mood: {mood_text}
Language: {lang_text} (ALL lyrics MUST be written entirely in {lang_text})
Vocalist: {gender_text}
Voice Age: {voice_age} -- {age_text}
Voice Type: {voice_type} -- {voice_desc}
"""
        if theme:
            prompt += f"\nTheme/Ideas: {theme}\n"

        prompt += """
IMPORTANT: 
- The lyrics MUST be 100% in the requested language
- CHORDS and LYRICS must be in SEPARATE sections (---CHORDS--- and ---LYRICS---)
- Make the song feel authentic and professional
- Dreamina prompt must capture the exact atmosphere of the song

Generate the complete package now."""

        return prompt

    def _parse_response(self, content):
        """Parse the structured AI response into a dict."""
        result = {}

        def extract(marker):
            pattern = rf"---{marker}---\s*(.*?)(?=\n---|$)"
            match = re.search(pattern, content, re.DOTALL)
            if match:
                return match.group(1).strip()
            return ""

        raw_title = extract("TITLE") or "Untitled Song"
        # Remove surrounding quotes (single, double, smart quotes)
        raw_title = raw_title.strip("\"'")
        for q in ["\u2018", "\u2019", "\u201c", "\u201d"]:
            raw_title = raw_title.strip(q)
        result["title"] = raw_title
        result["key"] = extract("KEY") or "C major"
        result["tempo"] = extract("TEMPO") or "80 BPM"
        result["progression"] = extract("PROGRESSION") or "C - G - Am - F"
        result["voice_type"] = extract("VOICE_TYPE") or "Default"
        result["chords_separate"] = extract("CHORDS") or ""
        result["lyrics_only"] = extract("LYRICS") or "Lyrics generation failed."
        result["suno_style"] = extract("SUNO_STYLE") or "Style generation failed."
        result["dreamina_positive"] = extract("DREAMINA") or "Dreamina prompt generation failed."
        result["dreamina_negative"] = extract("DREAMINA_NEGATIVE") or "blurry, low quality, deformed, ugly, watermark, text, signature, worst quality, messy, distorted"

        # Build combined lyrics_with_chords format (backward compat)
        chords = result["chords_separate"]
        lyrics = result["lyrics_only"]
        if chords:
            result["lyrics_with_chords"] = f"[CHORDS]\n{chords}\n\n[LYRICS]\n{lyrics}"
        else:
            result["lyrics_with_chords"] = lyrics

        if len(lyrics) < 50:
            print("[OpenRouter] Lyrics too short, parsing may have failed")
            return None

        return result


def test_generator():
    """Quick test function."""
    key = os.environ.get("OPENROUTER_API_KEY", "")
    if not key:
        print("No OPENROUTER_API_KEY set. Skipping test.")
        return

    gen = AIGenerator(key)
    result = gen.generate_song(
        genre="Pop", subgenre="Dance Pop",
        mood="Semangat (Goyang Terus)",
        language="english", gender="female",
        voice_type="soprano",
        theme="Celebrating freedom and happiness"
    )

    if result:
        print("=== TITLE ===")
        print(result["title"])
        print("\n=== CHORDS ===")
        print(result.get("chords_separate", "N/A"))
        print("\n=== LYRICS (first 500 chars) ===")
        print(result["lyrics_only"][:500])


if __name__ == "__main__":
    test_generator()
