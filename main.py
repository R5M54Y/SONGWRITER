"""
SongWriter Studio — Main Application v2 (Modern UI)
Built with CustomTkinter for a modern, clean interface.
Built by: RHIE

AI: OpenRouter (DeepSeek Chat) — via API key
"""

import sys
import os
import json
import threading
import webbrowser

# ── Fix Windows console encoding for Unicode characters (•, emoji, etc.) ──
if hasattr(sys.stdout, 'buffer') and sys.stdout.encoding and \
   sys.stdout.encoding.lower() in ('ascii', 'cp1252', 'ansi'):
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
if hasattr(sys.stderr, 'buffer') and sys.stderr.encoding and \
   sys.stderr.encoding.lower() in ('ascii', 'cp1252', 'ansi'):
    import io
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8', errors='replace')

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import customtkinter as ctk
from tkinter import messagebox

from genre_catalog import ALL_GENRES, GENRE_CATALOG
from universal_engine import SongWriterEngine, MOODS, VOICE_TYPES, VOICE_AGES
from lyric_banks import LANGUAGE_NAMES

try:
    import pyperclip
    HAS_PYPERCLIP = True
except ImportError:
    HAS_PYPERCLIP = False

# ── Config persistence ──
CONFIG_DIR = os.path.join(os.environ.get("APPDATA", os.path.expanduser("~")), "SongWriterStudio")
CONFIG_FILE = os.path.join(CONFIG_DIR, "config.json")

LANG_DISPLAY_KEYS = list(LANGUAGE_NAMES.keys())
LANG_DISPLAY_VALUES = [LANGUAGE_NAMES[k] for k in LANG_DISPLAY_KEYS]


def load_config():
    try:
        if os.path.exists(CONFIG_FILE):
            with open(CONFIG_FILE) as f:
                return json.load(f)
    except Exception:
        pass
    return {}


def save_config(data):
    try:
        os.makedirs(CONFIG_DIR, exist_ok=True)
        with open(CONFIG_FILE, "w") as f:
            json.dump(data, f)
    except Exception:
        pass


class SongWriterApp(ctk.CTk):
    """SongWriter Studio — Modern CustomTkinter GUI."""

    def __init__(self):
        super().__init__()

        # ── Window: Maximized (not fullscreen) ──
        self.title("SongWriter Studio — by RHIE")
        self.state("zoomed")  # Maximize on Windows
        self.minsize(1100, 700)

        # ── Theme: Light ──
        ctk.set_appearance_mode("light")
        ctk.set_default_color_theme("dark-blue")

        # ── Color scheme ──
        self.colors = {
            "accent": "#e94560",
            "accent_hover": "#ff6b81",
            "gold": "#b8860b",
            "purple": "#7c3aed",
            "cyan": "#0891b2",
            "green": "#16a34a",
            "text": "#0f172a",
            "text_secondary": "#475569",
            "card": "#ffffff",
            "card_border": "#d1d5db",
            "bg_dark": "#f1f5f9",
            "card_bg": "#f8fafc",
        }

        # ── State ──
        self.last_title = ""
        self.last_lyrics = ""
        self.last_chords = ""
        self.last_style = ""
        self.last_dreamina_pos = ""
        self.last_dreamina_neg = ""
        self.last_key = ""
        self.last_tempo = ""
        self.last_progression = ""
        self.last_voice_type = ""
        self.last_hashtags = ""
        self.is_ai_generated = False
        self._generating = False
        self._api_key = ""  # stored in memory only

        # ── Grid layout: header, body ──
        self.grid_rowconfigure(0, weight=0)
        self.grid_rowconfigure(1, weight=1)
        self.grid_columnconfigure(0, weight=1)

        self._build_header()
        self._build_body()

        # ── API Key Initialization ──
        saved_key = load_config().get("openrouter_api_key", "")
        if saved_key:
            self._api_key = saved_key
            self.status_label.configure(
                text="API Key loaded! Ready to generate.",
                text_color=self.colors["green"]
            )
            self.log("API", "OpenRouter API key loaded from saved config")
        else:
            # No API key saved — show Bootstrap-style modal
            self.log("API", "No saved OpenRouter API key found, showing setup modal")
            self.after(400, self._show_bootstrap_modal)

    # ═══════════════════ HEADER ═══════════════════

    def _build_header(self):
        header = ctk.CTkFrame(self, fg_color=self.colors["card"], corner_radius=10,
                               border_width=1, border_color=self.colors["card_border"])
        header.grid(row=0, column=0, sticky="new", padx=14, pady=(10, 6))

        header.grid_columnconfigure(0, weight=1)
        header.grid_columnconfigure(1, weight=0)

        # Left: Title
        title_frame = ctk.CTkFrame(header, fg_color="transparent")
        title_frame.grid(row=0, column=0, sticky="w", padx=20, pady=12)

        ctk.CTkLabel(title_frame, text="🎵 SongWriter Studio",
                      font=ctk.CTkFont("Segoe UI", 28, "bold"),
                      text_color=self.colors["gold"]).pack(side="left")

        ctk.CTkLabel(title_frame, text="v2.0 · AI",
                      font=ctk.CTkFont("Segoe UI", 14),
                      text_color=self.colors["cyan"]).pack(side="left", padx=(10, 0))

        # Right: Status + API button
        status_frame = ctk.CTkFrame(header, fg_color="transparent")
        status_frame.grid(row=0, column=1, sticky="e", padx=20, pady=12)

        self.api_btn = ctk.CTkButton(
            status_frame, text="🔑 API", width=64, height=32,
            font=ctk.CTkFont("Segoe UI", 12, "bold"),
            fg_color=self.colors["purple"], hover_color="#c084fc",
            corner_radius=6, command=self._show_api_settings_modal
        )
        self.api_btn.pack(side="right", padx=(0, 10))

        self.status_dot = ctk.CTkLabel(status_frame, text="●",
                                        font=ctk.CTkFont("Segoe UI", 18),
                                        text_color=self.colors["green"])
        self.status_dot.pack(side="right")

        self.status_label = ctk.CTkLabel(status_frame, text="Ready",
                                          font=ctk.CTkFont("Segoe UI", 14),
                                          text_color=self.colors["text_secondary"])
        self.status_label.pack(side="right", padx=(0, 6))

    # ═══════════════════ BODY ═══════════════════

    def _build_body(self):
        body = ctk.CTkFrame(self, fg_color="transparent")
        body.grid(row=1, column=0, sticky="nsew", padx=14, pady=(0, 10))
        body.grid_columnconfigure(1, weight=1)
        body.grid_columnconfigure(2, weight=0)
        body.grid_rowconfigure(0, weight=1)

        # Left: Settings panel (regular frame — no scroll needed on maximized)
        self._build_settings(body)

        # Center: Output panel
        self._build_output(body)

        # Right: Live Log panel
        self._build_log_panel(body)

    # ═══════════════════ SETTINGS (Compact + Big Fonts) ═══════════════════

    def _build_settings(self, parent):
        """Left panel: compact settings, big fonts, light theme."""
        settings_frame = ctk.CTkFrame(
            parent, fg_color=self.colors["card"],
            border_width=1, border_color=self.colors["card_border"],
            corner_radius=10, width=300
        )
        settings_frame.grid(row=0, column=0, sticky="nsw", padx=(0, 10), pady=0)

        # ── Title ──
        title_row = ctk.CTkFrame(settings_frame, fg_color="transparent")
        title_row.pack(fill="x", padx=16, pady=(12, 6))

        ctk.CTkLabel(
            title_row, text="⚙️ SETTINGS",
            font=ctk.CTkFont("Segoe UI", 20, "bold"),
            text_color=self.colors["gold"]
        ).pack(side="left")

        # ── Helper: compact combo ──
        def combo(parent_frame, var, values, cmd=None):
            return ctk.CTkComboBox(
                parent_frame, variable=var, values=values,
                state="readonly", command=cmd,
                height=34,
                dropdown_font=ctk.CTkFont("Segoe UI", 12),
                font=ctk.CTkFont("Segoe UI", 12),
                fg_color=self.colors["card_bg"],
                border_width=1,
                border_color=self.colors["card_border"],
                corner_radius=6
            )

        # ── Top pair: GENRE + SUB GENRE ──
        pair1 = ctk.CTkFrame(settings_frame, fg_color="transparent")
        pair1.pack(fill="x", padx=16, pady=(0, 6))
        pair1.grid_columnconfigure(0, weight=1, pad=4)
        pair1.grid_columnconfigure(1, weight=1, pad=4)

        ctk.CTkLabel(pair1, text="🎸 Genre",
                      font=ctk.CTkFont("Segoe UI", 11, "bold"),
                      text_color=self.colors["text"]).grid(row=0, column=0, sticky="w")
        ctk.CTkLabel(pair1, text="🔽 Sub Genre",
                      font=ctk.CTkFont("Segoe UI", 11, "bold"),
                      text_color=self.colors["text"]).grid(row=0, column=1, sticky="w")

        self.genre_var = ctk.StringVar(value=ALL_GENRES[0])
        self.genre_combo = combo(pair1, self.genre_var, ALL_GENRES, cmd=self._on_genre_change)
        self.genre_combo.grid(row=1, column=0, sticky="ew", padx=(0, 6))

        self.subgenre_var = ctk.StringVar(value="")
        self.subgenre_combo = combo(pair1, self.subgenre_var, [""])
        self.subgenre_combo.grid(row=1, column=1, sticky="ew")
        self._refresh_subgenres()

        # Genre desc
        self.genre_desc = ctk.CTkLabel(
            settings_frame, text=self._genre_desc(ALL_GENRES[0]),
            font=ctk.CTkFont("Segoe UI", 9, slant="italic"),
            text_color=self.colors["text_secondary"], justify="left"
        )
        self.genre_desc.pack(fill="x", padx=18, pady=(0, 4))

        # ── Middle pair: MOOD + BAHASA ──
        pair2 = ctk.CTkFrame(settings_frame, fg_color="transparent")
        pair2.pack(fill="x", padx=16, pady=(0, 6))
        pair2.grid_columnconfigure(0, weight=1, pad=4)
        pair2.grid_columnconfigure(1, weight=1, pad=4)

        ctk.CTkLabel(pair2, text="🎭 Mood",
                      font=ctk.CTkFont("Segoe UI", 11, "bold"),
                      text_color=self.colors["text"]).grid(row=0, column=0, sticky="w")
        ctk.CTkLabel(pair2, text="🌐 Bahasa",
                      font=ctk.CTkFont("Segoe UI", 11, "bold"),
                      text_color=self.colors["text"]).grid(row=0, column=1, sticky="w")

        self.mood_var = ctk.StringVar(value=MOODS[0])
        combo(pair2, self.mood_var, MOODS).grid(row=1, column=0, sticky="ew", padx=(0, 6))

        self.lang_var = ctk.StringVar()
        default_lang = LANG_DISPLAY_VALUES[LANG_DISPLAY_KEYS.index("indonesian")] if "indonesian" in LANG_DISPLAY_KEYS else LANG_DISPLAY_VALUES[0]
        self.lang_var.set(default_lang)
        combo(pair2, self.lang_var, LANG_DISPLAY_VALUES).grid(row=1, column=1, sticky="ew")

        # ── Voice Type (single row) ──
        vt_frame = ctk.CTkFrame(settings_frame, fg_color="transparent")
        vt_frame.pack(fill="x", padx=16, pady=(0, 6))

        ctk.CTkLabel(vt_frame, text="🎤 Jenis Suara",
                      font=ctk.CTkFont("Segoe UI", 11, "bold"),
                      text_color=self.colors["text"]).pack(anchor="w")
        self.voice_var = ctk.StringVar(value=VOICE_TYPES[0])
        combo(vt_frame, self.voice_var, VOICE_TYPES).pack(fill="x", pady=(2, 0))

        # ── Bottom pair: VOKALIS + USIA ──
        pair4 = ctk.CTkFrame(settings_frame, fg_color="transparent")
        pair4.pack(fill="x", padx=16, pady=(0, 6))
        pair4.grid_columnconfigure(0, weight=1, pad=4)
        pair4.grid_columnconfigure(1, weight=1, pad=4)

        # Vokalis (left)
        gen_frame = ctk.CTkFrame(pair4, fg_color="transparent")
        gen_frame.grid(row=0, column=0, sticky="nsew")
        ctk.CTkLabel(gen_frame, text="👤 Vokalis",
                      font=ctk.CTkFont("Segoe UI", 11, "bold"),
                      text_color=self.colors["text"]).pack(anchor="w")
        gen_inner = ctk.CTkFrame(gen_frame, fg_color="transparent")
        gen_inner.pack(fill="x", pady=(3, 0))
        self.gender_var = ctk.StringVar(value="female")
        for val, lbl in [("female", "👩 Female"), ("male", "👨 Male"), ("duet", "👫 Duet")]:
            rb = ctk.CTkRadioButton(
                gen_inner, text=lbl, variable=self.gender_var, value=val,
                font=ctk.CTkFont("Segoe UI", 10),
                fg_color=self.colors["accent"],
                hover_color=self.colors["accent_hover"],
                text_color=self.colors["text"]
            )
            rb.pack(anchor="w", pady=(1, 0))

        # Usia (right)
        age_frame = ctk.CTkFrame(pair4, fg_color="transparent")
        age_frame.grid(row=0, column=1, sticky="nsew")
        ctk.CTkLabel(age_frame, text="🧒 Usia Vokal",
                      font=ctk.CTkFont("Segoe UI", 11, "bold"),
                      text_color=self.colors["text"]).pack(anchor="w")
        age_inner = ctk.CTkFrame(age_frame, fg_color="transparent")
        age_inner.pack(fill="x", pady=(3, 0))
        self.age_var = ctk.StringVar(value="Dewasa")
        for val, lbl in [("Anak-anak", "🧸 Anak"), ("Remaja", "🧑 Remaja"), ("Dewasa", "👨 Dewasa")]:
            rb = ctk.CTkRadioButton(
                age_inner, text=lbl, variable=self.age_var, value=val,
                font=ctk.CTkFont("Segoe UI", 10),
                fg_color=self.colors["accent"],
                hover_color=self.colors["accent_hover"],
                text_color=self.colors["text"]
            )
            rb.pack(anchor="w", pady=(1, 0))

        # ── Theme ──
        tema_frame = ctk.CTkFrame(settings_frame, fg_color="transparent")
        tema_frame.pack(fill="x", padx=16, pady=(0, 6))

        ctk.CTkLabel(tema_frame, text="✏️ Tema (Opsional)",
                      font=ctk.CTkFont("Segoe UI", 11, "bold"),
                      text_color=self.colors["text"]).pack(anchor="w")
        self.tema_entry = ctk.CTkTextbox(
            tema_frame, height=42,
            font=ctk.CTkFont("Segoe UI", 11),
            fg_color=self.colors["card_bg"], border_width=1,
            border_color=self.colors["card_border"],
            corner_radius=6, text_color=self.colors["text"]
        )
        self.tema_entry.pack(fill="x", pady=(3, 0))
        self.tema_entry.insert("0.0", "Contoh: perjuangan anak rantau...")

        # ── Generate ──
        self.generate_btn = ctk.CTkButton(
            settings_frame, text="🔥 GENERATE NOW!",
            font=ctk.CTkFont("Segoe UI", 20, "bold"),
            fg_color=self.colors["accent"],
            hover_color=self.colors["accent_hover"],
            height=48, corner_radius=8,
            command=self._on_generate
        )
        self.generate_btn.pack(fill="x", padx=16, pady=(10, 16))

    # ═══════════════════ OUTPUT (TabView) ═══════════════════

    def _build_output(self, parent):
        """Right panel using CTkTabView."""
        out_frame = ctk.CTkFrame(parent, fg_color=self.colors["card"],
                                  border_width=1, border_color=self.colors["card_border"],
                                  corner_radius=10)
        out_frame.grid(row=0, column=1, sticky="nsew")
        out_frame.grid_rowconfigure(1, weight=1)
        out_frame.grid_columnconfigure(0, weight=1)

        # ── Title Section ──
        title_card = ctk.CTkFrame(out_frame, fg_color=self.colors["card_bg"],
                                   border_width=1, border_color=self.colors["card_border"],
                                   corner_radius=8)
        title_card.grid(row=0, column=0, sticky="new", padx=12, pady=(12, 6))
        title_card.grid_columnconfigure(0, weight=1)

        title_hdr = ctk.CTkFrame(title_card, fg_color="transparent")
        title_hdr.grid(row=0, column=0, sticky="ew", padx=16, pady=(8, 0))

        ctk.CTkLabel(title_hdr, text="🎵 TITLE",
                      font=ctk.CTkFont("Segoe UI", 13, "bold"),
                      text_color=self.colors["gold"]).pack(side="left")

        self.title_copy_btn = ctk.CTkButton(
            title_hdr, text="📋 Copy", width=72, height=30,
            font=ctk.CTkFont("Segoe UI", 12, "bold"),
            fg_color=self.colors["purple"], hover_color="#c084fc",
            corner_radius=6, command=lambda: self._copy(self.last_title)
        )
        self.title_copy_btn.pack(side="right")

        self.title_display = ctk.CTkLabel(
            title_card, text="[Title will appear here after generation]",
            font=ctk.CTkFont("Segoe UI", 24, "bold"),
            text_color=self.colors["text"], anchor="w", justify="left"
        )
        self.title_display.grid(row=1, column=0, sticky="ew", padx=16, pady=(4, 0))

        self.meta_display = ctk.CTkLabel(
            title_card, text="",
            font=ctk.CTkFont("Segoe UI", 13),
            text_color=self.colors["text_secondary"], anchor="w", justify="left"
        )
        self.meta_display.grid(row=2, column=0, sticky="ew", padx=16, pady=(0, 8))

        # ── TabView ──
        self.tabs = ctk.CTkTabview(out_frame, fg_color=self.colors["card_bg"],
                                    segmented_button_fg_color="#e2e8f0",
                                    segmented_button_selected_color=self.colors["accent"],
                                    segmented_button_selected_hover_color=self.colors["accent_hover"],
                                    segmented_button_unselected_color="#e2e8f0",
                                    text_color="#0f172a",
                                    corner_radius=8)
        self.tabs.grid(row=1, column=0, sticky="nsew", padx=12, pady=(6, 12))

        # Create tabs
        self.tab_lyrics = self.tabs.add("Lyrics")
        self.tab_chords = self.tabs.add("Chords")
        self.tab_style = self.tabs.add("Suno Style")
        self.tab_dreamina = self.tabs.add("Dreamina")
        self.tab_hashtags = self.tabs.add("Hashtags")
        self.tab_all = self.tabs.add("All Output")

        self._build_tab_lyrics()
        self._build_tab_chords()
        self._build_tab_style()
        self._build_tab_dreamina()
        self._build_tab_hashtags()
        self._build_tab_all()

    def _make_textbox(self, parent):
        textbox = ctk.CTkTextbox(
            parent, font=ctk.CTkFont("Consolas", 16),
            fg_color=self.colors["card_bg"], text_color=self.colors["text"],
            border_width=0, corner_radius=6,
            wrap="word"
        )
        textbox.pack(fill="both", expand=True, pady=(6, 0))
        return textbox

    def _make_tab_header(self, parent, text, copy_text, btn_text="📋 Copy"):
        hdr = ctk.CTkFrame(parent, fg_color="transparent")
        hdr.pack(fill="x", pady=(8, 4))

        ctk.CTkLabel(hdr, text=text,
                      font=ctk.CTkFont("Segoe UI", 16, "bold"),
                      text_color=self.colors["gold"]).pack(side="left")

        ctk.CTkButton(
            hdr, text=btn_text, width=72, height=30,
            font=ctk.CTkFont("Segoe UI", 12, "bold"),
            fg_color=self.colors["green"], hover_color="#16a34a",
            corner_radius=6, command=lambda: self._copy(copy_text())
        ).pack(side="right")

    def _build_tab_lyrics(self):
        self._make_tab_header(self.tab_lyrics, "LYRICS",
                             lambda: self.last_lyrics)
        self.lyrics_text = self._make_textbox(self.tab_lyrics)
        self.lyrics_text.insert("0.0", "Lyrics will appear here after generation...\n\nGenerate a song to see the magic!")
        self.lyrics_text.configure(state="disabled")

    def _build_tab_chords(self):
        self._make_tab_header(self.tab_chords, "CHORDS",
                             lambda: self.last_chords)
        self.chords_text = self._make_textbox(self.tab_chords)
        self.chords_text.insert("0.0", "Chords will appear here separately from lyrics...")
        self.chords_text.configure(state="disabled")

    def _build_tab_style(self):
        self._make_tab_header(self.tab_style, "🎚️ SUNO AI STYLE PROMPT",
                             lambda: self.last_style)
        self.style_text = self._make_textbox(self.tab_style)
        self.style_text.insert("0.0", "Suno AI style prompt in detailed list format will appear here...")
        self.style_text.configure(state="disabled")

    def _build_tab_dreamina(self):
        self._make_tab_header(self.tab_dreamina, "🎨 DREAMINA COVER ART",
                             lambda: self.last_dreamina_pos)

        ctk.CTkLabel(self.tab_dreamina, text="🌟 POSITIVE PROMPT:",
                      font=ctk.CTkFont("Segoe UI", 14, "bold"),
                      text_color=self.colors["text"]).pack(anchor="w", pady=(6, 0))

        self.dreamina_text = self._make_textbox(self.tab_dreamina)
        self.dreamina_text.insert("0.0", "Cover art positive prompt will appear here...")
        self.dreamina_text.configure(state="disabled")

        neg_hdr = ctk.CTkFrame(self.tab_dreamina, fg_color="transparent")
        neg_hdr.pack(fill="x", pady=(8, 4))

        ctk.CTkLabel(neg_hdr, text="🚫 NEGATIVE PROMPT:",
                      font=ctk.CTkFont("Segoe UI", 14, "bold"),
                      text_color=self.colors["accent"]).pack(side="left")

        ctk.CTkButton(
            neg_hdr, text="📋 Copy−", width=72, height=30,
            font=ctk.CTkFont("Segoe UI", 12, "bold"),
            fg_color="#6c757d", hover_color="#5c636a",
            corner_radius=6, command=lambda: self._copy(self.last_dreamina_neg)
        ).pack(side="right")

        self.neg_text = self._make_textbox(self.tab_dreamina)
        self.neg_text.insert("0.0", "Cover art negative prompt will appear here...")
        self.neg_text.configure(state="disabled")

    def _build_tab_hashtags(self):
        self._make_tab_header(self.tab_hashtags, "🏷️ HASHTAGS",
                             lambda: self.last_hashtags)
        self.hashtags_text = self._make_textbox(self.tab_hashtags)
        self.hashtags_text.insert("0.0", "Hashtags will appear here after generation...")
        self.hashtags_text.configure(state="disabled")

    def _build_tab_all(self):
        self._make_tab_header(self.tab_all, "📋 COMPLETE OUTPUT",
                             lambda: self._get_all_output_text(), "📋 Copy All")
        self.all_text = self._make_textbox(self.tab_all)
        self.all_text.insert("0.0", "All generated content will appear here...")
        self.all_text.configure(state="disabled")

    # ═══════════════════ LIVE LOG PANEL ═══════════════════

    def _build_log_panel(self, parent):
        """Right panel: live running log in monospace, read-only."""
        log_frame = ctk.CTkFrame(parent, fg_color=self.colors["card"],
                                  border_width=1, border_color=self.colors["card_border"],
                                  corner_radius=10, width=300)
        log_frame.grid(row=0, column=2, sticky="nsew", padx=(0, 0), pady=0)
        log_frame.grid_propagate(False)
        log_frame.grid_rowconfigure(0, weight=0)
        log_frame.grid_rowconfigure(1, weight=1)
        log_frame.grid_columnconfigure(0, weight=1)

        # Header
        hdr = ctk.CTkFrame(log_frame, fg_color="transparent")
        hdr.grid(row=0, column=0, sticky="ew", padx=14, pady=(10, 4))

        ctk.CTkLabel(hdr, text="📋 LIVE LOG",
                      font=ctk.CTkFont("Segoe UI", 14, "bold"),
                      text_color=self.colors["cyan"]).pack(side="left")

        self.log_clear_btn = ctk.CTkButton(
            hdr, text="Clear", width=60, height=28,
            font=ctk.CTkFont("Segoe UI", 11, "bold"),
            fg_color="#6c757d", hover_color="#5c636a",
            corner_radius=6, command=self._clear_log
        )
        self.log_clear_btn.pack(side="right")

        # Scrollable log textbox
        self.log_textbox = ctk.CTkTextbox(
            log_frame, font=ctk.CTkFont("Consolas", 14),
            fg_color=self.colors["card_bg"], text_color=self.colors["text"],
            border_width=0, corner_radius=4,
            wrap="word", state="disabled"
        )
        self.log_textbox.grid(row=1, column=0, sticky="nsew", padx=8, pady=(2, 8))

        # Initial log
        self.log("System", "SongWriter Studio v2.0 initialized")

    def log(self, tag, message):
        """Append a timestamped log line to the live log panel."""
        from datetime import datetime
        ts = datetime.now().strftime("%H:%M:%S")
        line = f"[{ts}] [{tag}] {message}"
        self.log_textbox.configure(state="normal")
        self.log_textbox.insert("end", line + "\n")
        self.log_textbox.see("end")
        self.log_textbox.configure(state="disabled")

    def _clear_log(self):
        self.log_textbox.configure(state="normal")
        self.log_textbox.delete("0.0", "end")
        self.log_textbox.configure(state="disabled")
        self.log("System", "Log cleared")

    # ═══════════════════ HANDLERS ═══════════════════

    def _genre_desc(self, name):
        d = GENRE_CATALOG.get(name, {})
        return d.get("description", "")

    def _on_genre_change(self, choice=None):
        genre = self.genre_var.get()
        self.genre_desc.configure(text=self._genre_desc(genre))
        self._refresh_subgenres()

    def _refresh_subgenres(self):
        genre = self.genre_var.get()
        data = GENRE_CATALOG.get(genre, {})
        subs = data.get("subgenres", [])
        vals = [""] + subs
        self.subgenre_combo.configure(values=vals)
        self.subgenre_var.set("")

    def _get_lang_key(self):
        display = self.lang_var.get()
        for k, v in LANGUAGE_NAMES.items():
            if v == display:
                return k
        return "indonesian"

    # ═══════════════════ BOOTSTRAP-STYLE MODAL ═══════════════════

    def _show_bootstrap_modal(self):
        """
        Bootstrap-like modal: dark overlay + centered white card.
        User MUST enter a valid API key or close the app.
        """
        # ── Overlay (semi-transparent dark backdrop) ──
        overlay = ctk.CTkFrame(self, fg_color="#000000", corner_radius=0)
        overlay.place(relx=0, rely=0, relwidth=1, relheight=1)
        overlay.lift()

        # ── Modal Card ──
        modal = ctk.CTkFrame(
            overlay, fg_color="#1e1e2e",
            border_width=0, corner_radius=12,
            width=520, height=420
        )
        modal.place(relx=0.5, rely=0.5, anchor="center")
        modal.configure(width=520, height=420)

        # Inner padded area
        inner = ctk.CTkFrame(modal, fg_color="transparent")
        inner.pack(fill="both", expand=True, padx=28, pady=24)

        # ── Bootstrap-style header ──
        ctk.CTkLabel(
            inner, text="OpenRouter API Key (DeepSeek Free)",
            font=ctk.CTkFont("Segoe UI", 20, "bold"),
            text_color="#f8f9fa"  # Bootstrap light
        ).pack(anchor="w")

        ctk.CTkLabel(
            inner, text="",
            font=ctk.CTkFont("Segoe UI", 4)
        ).pack()

        ctk.CTkLabel(
            inner,
            text="SongWriter Studio needs an OpenRouter API key to generate lyrics via AI.\n"
                 "Get your FREE API key from OpenRouter — no credit card required.\n"
                 "Free tier using DeepSeek Chat: 20 requests/min, 200 requests/day!",
            font=ctk.CTkFont("Segoe UI", 11),
            text_color="#adb5bd",  # Bootstrap secondary
            justify="left"
        ).pack(anchor="w")

        ctk.CTkLabel(
            inner, text="",
            font=ctk.CTkFont("Segoe UI", 6)
        ).pack()

        # ── Link button (Bootstrap link style) ──
        link_btn = ctk.CTkButton(
            inner,
            text="  openrouter.ai/keys  →  Get your FREE API Key",
            font=ctk.CTkFont("Segoe UI", 10),
            fg_color="#212529",  # Bootstrap dark
            hover_color="#373b3e",
            border_width=1,
            border_color="#0dcaf0",  # Bootstrap info
            height=36, anchor="w",
            command=lambda: webbrowser.open("https://openrouter.ai/keys")
        )
        link_btn.pack(fill="x")

        ctk.CTkLabel(
            inner, text="",
            font=ctk.CTkFont("Segoe UI", 6)
        ).pack()

        # ── Input group (Bootstrap form style) ──
        ctk.CTkLabel(
            inner, text="API Key",
            font=ctk.CTkFont("Segoe UI", 10, "bold"),
            text_color="#ced4da",  # Bootstrap light gray
            anchor="w"
        ).pack(fill="x")

        key_entry = ctk.CTkEntry(
            inner, placeholder_text="Paste your Gemini API key here...",
            font=ctk.CTkFont("Consolas", 13),
            show="•", height=38,
            fg_color="#0d0d20",
            border_width=1,
            border_color="#495057",  # Bootstrap gray
            corner_radius=4
        )
        key_entry.pack(fill="x", pady=(4, 0))
        key_entry.focus_set()

        # Error label
        error_label = ctk.CTkLabel(
            inner, text="",
            font=ctk.CTkFont("Segoe UI", 10),
            text_color="#dc3545",  # Bootstrap danger
            anchor="w"
        )
        error_label.pack(fill="x")

        ctk.CTkLabel(
            inner, text="",
            font=ctk.CTkFont("Segoe UI", 4)
        ).pack()

        # ── Modal footer (Bootstrap-style button group) ──
        footer = ctk.CTkFrame(inner, fg_color="transparent")
        footer.pack(fill="x", side="bottom", pady=(8, 0))

        # Helper to close everything
        def force_close():
            try:
                self.destroy()
            except Exception:
                os._exit(0)

        def validate_and_save():
            key = key_entry.get().strip()
            if not key:
                error_label.configure(text="⚠️ API key cannot be empty.")
                return
            if len(key) < 10:
                error_label.configure(text="⚠️ Key looks too short. Double-check it.")
                return
            # Save key
            save_config({"openrouter_api_key": key})
            self._api_key = key
            self.status_label.configure(
                text="API Key saved! Ready to generate.",
                text_color=self.colors["green"]
            )
            self.log("API", "OpenRouter API key saved and activated")
            # Remove overlay + modal
            overlay.destroy()

        # Close button (Bootstrap secondary)
        close_btn = ctk.CTkButton(
            footer, text="Close",
            font=ctk.CTkFont("Segoe UI", 11),
            fg_color="#6c757d",  # Bootstrap secondary
            hover_color="#5c636a",
            height=36, width=90,
            corner_radius=4,
            command=force_close
        )
        close_btn.pack(side="left")

        # Save button (Bootstrap primary)
        save_btn = ctk.CTkButton(
            footer, text="Save changes",
            font=ctk.CTkFont("Segoe UI", 11, "bold"),
            fg_color="#0d6efd",  # Bootstrap primary
            hover_color="#0b5ed7",
            height=36, width=120,
            corner_radius=4,
            command=validate_and_save
        )
        save_btn.pack(side="right")

        # Bindings
        key_entry.bind("<Return>", lambda e: validate_and_save())

    # ═══════════════════ API SETTINGS MODAL ═══════════════════

    def _show_api_settings_modal(self):
        """
        Reuse the Bootstrap modal style to let user CHANGE API key anytime.
        Cancel button just closes (does NOT quit). Pre-fills current key.
        """
        overlay = ctk.CTkFrame(self, fg_color="#000000", corner_radius=0)
        overlay.place(relx=0, rely=0, relwidth=1, relheight=1)
        overlay.lift()

        modal = ctk.CTkFrame(
            overlay, fg_color="#1e1e2e",
            border_width=0, corner_radius=12,
            width=520, height=420
        )
        modal.place(relx=0.5, rely=0.5, anchor="center")
        modal.configure(width=520, height=420)

        inner = ctk.CTkFrame(modal, fg_color="transparent")
        inner.pack(fill="both", expand=True, padx=28, pady=24)

        ctk.CTkLabel(
            inner, text="🔑 Change API Key",
            font=ctk.CTkFont("Segoe UI", 20, "bold"),
            text_color="#f8f9fa"
        ).pack(anchor="w")

        ctk.CTkLabel(
            inner, text="",
            font=ctk.CTkFont("Segoe UI", 4)
        ).pack()

        ctk.CTkLabel(
            inner,
            text="Update your OpenRouter API key here.\n"
                 "The key is saved automatically so you won't need to re-enter it next time.",
            font=ctk.CTkFont("Segoe UI", 11),
            text_color="#adb5bd",
            justify="left"
        ).pack(anchor="w")

        ctk.CTkLabel(
            inner, text="",
            font=ctk.CTkFont("Segoe UI", 6)
        ).pack()

        # ── Link button ──
        link_btn = ctk.CTkButton(
            inner,
            text="  openrouter.ai/keys  →  Get your FREE API Key",
            font=ctk.CTkFont("Segoe UI", 10),
            fg_color="#212529",
            hover_color="#373b3e",
            border_width=1,
            border_color="#0dcaf0",
            height=36, anchor="w",
            command=lambda: webbrowser.open("https://openrouter.ai/keys")
        )
        link_btn.pack(fill="x")

        ctk.CTkLabel(
            inner, text="",
            font=ctk.CTkFont("Segoe UI", 6)
        ).pack()

        # ── Input field ──
        ctk.CTkLabel(
            inner, text="API Key",
            font=ctk.CTkFont("Segoe UI", 10, "bold"),
            text_color="#ced4da",
            anchor="w"
        ).pack(fill="x")

        key_entry = ctk.CTkEntry(
            inner, placeholder_text="Paste your OpenRouter API key here...",
            font=ctk.CTkFont("Consolas", 13),
            show="•", height=38,
            fg_color="#0d0d20",
            border_width=1,
            border_color="#495057",
            corner_radius=4
        )
        key_entry.pack(fill="x", pady=(4, 0))

        # Pre-fill with current key
        if self._api_key:
            key_entry.insert("0", self._api_key)

        key_entry.focus_set()

        error_label = ctk.CTkLabel(
            inner, text="",
            font=ctk.CTkFont("Segoe UI", 10),
            text_color="#dc3545",
            anchor="w"
        )
        error_label.pack(fill="x")

        ctk.CTkLabel(
            inner, text="",
            font=ctk.CTkFont("Segoe UI", 4)
        ).pack()

        # ── Footer ──
        footer = ctk.CTkFrame(inner, fg_color="transparent")
        footer.pack(fill="x", side="bottom", pady=(8, 0))

        def cancel():
            overlay.destroy()

        def save():
            key = key_entry.get().strip()
            if not key:
                error_label.configure(text="⚠️ API key cannot be empty.")
                return
            if len(key) < 10:
                error_label.configure(text="⚠️ Key looks too short. Double-check it.")
                return
            save_config({"openrouter_api_key": key})
            self._api_key = key
            self.status_label.configure(
                text="🔑 API Key updated!",
                text_color=self.colors["green"]
            )
            self.log("API", "OpenRouter API key changed via settings modal")
            overlay.destroy()

        # Cancel
        cancel_btn = ctk.CTkButton(
            footer, text="Cancel",
            font=ctk.CTkFont("Segoe UI", 11),
            fg_color="#6c757d",
            hover_color="#5c636a",
            height=36, width=90,
            corner_radius=4,
            command=cancel
        )
        cancel_btn.pack(side="left")

        # Save
        save_btn = ctk.CTkButton(
            footer, text="Save changes",
            font=ctk.CTkFont("Segoe UI", 11, "bold"),
            fg_color="#0d6efd",  # Bootstrap primary
            hover_color="#0b5ed7",
            height=36, width=120,
            corner_radius=4,
            command=save
        )
        save_btn.pack(side="right")

        key_entry.bind("<Return>", lambda e: save())

    def _force_close(self):
        try:
            self.destroy()
        except Exception:
            os._exit(0)

    # ═══════════════════ GENERATE ═══════════════════

    def _on_generate(self):
        if self._generating:
            return

        # Clear log on new generation
        self._clear_log()

        api_key = self._api_key  # use stored key (saved on first modal)
        if api_key:
            save_config({"openrouter_api_key": api_key})

        self._generating = True
        self.generate_btn.configure(state="disabled", text="⏳ Generating...")
        self.status_label.configure(text="⏳ Composing your masterpiece...", text_color=self.colors["gold"])

        genre = self.genre_var.get()
        mood = self.mood_var.get()
        language = self._get_lang_key()
        subgenre = self.subgenre_var.get() or None
        gender = self.gender_var.get()
        voice_type = self.voice_var.get()
        voice_age = self.age_var.get()
        tema = self.tema_entry.get("0.0", "end").strip()
        if tema in ["", "Contoh: perjuangan anak rantau..."]:
            tema = ""

        self.log("Generate", f"Starting — {genre}/{subgenre or 'auto'} · {mood} · {language} · {voice_type}")

        thread = threading.Thread(
            target=self._generate_thread,
            args=(api_key, genre, subgenre, mood, language, gender, voice_type, voice_age, tema)
        )
        thread.daemon = True
        thread.start()

    def _generate_thread(self, api_key, genre, subgenre, mood, language, gender, voice_type, voice_age, tema):
        try:
            self.after(0, self.log, "AI", "Calling OpenRouter API (DeepSeek Chat Free)...")
            engine = SongWriterEngine(
                genre=genre, mood=mood, subgenre=subgenre,
                tema_kustom=tema, gender=gender, language=language,
                voice_type=voice_type, voice_age=voice_age, api_key=api_key
            )
            result = engine.generate()
            is_ai = result.get("is_ai_generated", False)
            ai_err = result.get("ai_error", "")
            if is_ai:
                if ai_err:
                    self.after(0, self.log, "AI", f"Partial AI success with error: {ai_err[:80]}")
                else:
                    self.after(0, self.log, "AI", "Lyrics generated successfully via OpenRouter")
            else:
                if ai_err:
                    self.after(0, self.log, "AI", f"Failed: {ai_err[:80]}")
                else:
                    self.after(0, self.log, "Library", "No API key — used lyric bank fallback")
            self.after(0, self._on_result, result)
        except Exception as e:
            self.after(0, self.log, "Error", f"Generation thread crashed: {str(e)}")
            self.after(0, self._on_error, str(e))
    def _on_result(self, result):
        title = result.get("title", "Untitled")
        lyrics = result.get("lyrics_only", "")
        chords = result.get("chords_separate", "")
        style = result.get("suno_style", "")
        dreamina_pos = result.get("dreamina_positive", "")
        dreamina_neg = result.get("dreamina_negative", "")
        key = result.get("key", "C major")
        tempo = result.get("tempo", "80 BPM")
        prog = result.get("progression", "C - G - Am - F")
        voice_type = result.get("voice_type", "Soprano")
        is_ai = result.get("is_ai_generated", False)
        ai_error = result.get("ai_error", "")

        self.last_title = title
        self.last_lyrics = lyrics
        self.last_chords = chords
        self.last_style = style
        self.last_dreamina_pos = dreamina_pos
        self.last_dreamina_neg = dreamina_neg
        self.last_key = key
        self.last_tempo = tempo
        self.last_progression = prog
        self.last_voice_type = voice_type
        self.is_ai_generated = is_ai

        self.title_display.configure(text=f"{title}")
        badge = "AI" if is_ai else "Library"
        self.meta_display.configure(text=f"{key}  |  {tempo}  |  {prog}  |  {badge}")

        self._set_text(self.lyrics_text, lyrics)
        self._set_text(self.chords_text, chords if chords else "(Chords will appear here when generated by AI)")
        self._set_text(self.style_text, style)
        self._set_text(self.dreamina_text, dreamina_pos)
        self._set_text(self.neg_text, dreamina_neg)

        hashtags = result.get("hashtags", "")
        self.last_hashtags = hashtags
        self._set_text(self.hashtags_text, hashtags if hashtags else "(Hashtags will appear here when generated by AI)")

        all_out = (
            f"TITLE: {title}\n"
            f"KEY: {key}  |  TEMPO: {tempo}  |  PROGRESSION: {prog}\n"
            f"VOICE: {voice_type}  |  SOURCE: {'🤖 AI' if is_ai else '📚 Library'}\n\n"
            f"{'─'*60}\n  LYRICS\n{'─'*60}\n\n{lyrics}\n\n"
            f"{'─'*60}\n  SUNO STYLE\n{'─'*60}\n\n{style}\n\n"
            f"{'─'*60}\n  DREAMINA POSITIVE\n{'─'*60}\n\n{dreamina_pos}\n\n"
            f"{'─'*60}\n  DREAMINA NEGATIVE\n{'─'*60}\n\n{dreamina_neg}\n\n"
            f"{'─'*60}\n  HASHTAGS\n{'─'*60}\n\n{hashtags}\n\n"
            f"SongWriter Studio v2.0 — by RHIE"
        )
        self._set_text(self.all_text, all_out)

        self._generating = False
        self.generate_btn.configure(state="normal", text="🔥 GENERATE NOW!")
        
        self.log("Result", f"\"{title}\" ready — {badge}")

        if ai_error:
            # AI was attempted but failed — show error
            short_err = ai_error[:60] + "..." if len(ai_error) > 60 else ai_error
            self.status_label.configure(
                text=f"✅ \"{title}\" — {badge} (AI error: {short_err})",
                text_color=self.colors["gold"]
            )
            self.log("AI", f"Error during generation: {short_err}")
        else:
            self.status_label.configure(
                text=f"✅ \"{title}\" — {badge}",
                text_color=self.colors["green"]
            )

    def _on_error(self, msg):
        self._generating = False
        self.generate_btn.configure(state="normal", text="🔥 GENERATE NOW!")
        self.log("Error", f"Generation failed: {msg}")
        messagebox.showerror("Error", f"Generation failed:\n\n{msg}")
        self.status_label.configure(text="❌ Error", text_color=self.colors["accent"])

    # ── Utilities ──

    def _set_text(self, widget, text):
        widget.configure(state="normal")
        widget.delete("0.0", "end")
        widget.insert("0.0", text)
        widget.configure(state="disabled")

    def _copy(self, text):
        if not text:
            messagebox.showwarning("Empty", "Nothing to copy yet. Generate first!")
            return
        try:
            if HAS_PYPERCLIP:
                pyperclip.copy(text)
            else:
                self.clipboard_clear()
                self.clipboard_append(text)
            self.status_label.configure(text="✅ Copied to clipboard!", text_color=self.colors["green"])
        except Exception as e:
            messagebox.showerror("Error", f"Copy failed: {str(e)}")

    def _copy_all(self):
        """Copy all output to clipboard."""
        text = self._get_all_output_text()
        self._copy(text)

    def _get_all_output_text(self):
        """Return formatted all-output text."""
        if not self.last_title:
            messagebox.showwarning("Empty", "Nothing to copy yet. Generate first!")
            return ""
        return (
            f"TITLE: {self.last_title}\n"
            f"KEY: {self.last_key}  |  TEMPO: {self.last_tempo}  |  PROGRESSION: {self.last_progression}\n"
            f"SOURCE: {'🤖 AI' if self.is_ai_generated else '📚 Library'}\n\n"
            f"─── LYRICS ───\n\n{self.last_lyrics}\n\n"
            f"─── SUNO STYLE ───\n\n{self.last_style}\n\n"
            f"─── DREAMINA POSITIVE ───\n\n{self.last_dreamina_pos}\n\n"
            f"─── DREAMINA NEGATIVE ───\n\n{self.last_dreamina_neg}\n\n"
            f"─── HASHTAGS ───\n\n{self.last_hashtags}"
        )


if __name__ == "__main__":
    print("=" * 50)
    print("   SongWriter Studio v2.0 -- by RHIE")
    print("   Modern UI with CustomTkinter")
    print("=" * 50)
    print()
    app = SongWriterApp()
    app.mainloop()
