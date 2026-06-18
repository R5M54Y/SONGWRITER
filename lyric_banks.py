"""
SongWriter Studio — Lyric Banks (Multi-Language)
Bank frasa lirik untuk setiap genre, mood, DAN bahasa.
Mendukung: English, Indonesian, Javanese, Sundanese
"""

# ── Language codes ──
LANGUAGE_NAMES = {
    "english": "🇬🇧 English",
    "spanish": "🇪🇸 Spanish",
    "french": "🇫🇷 French",
    "korean": "🇰🇷 Korean",
    "japanese": "🇯🇵 Japanese",
    "indonesian": "🇮🇩 Indonesia",
    "javanese": "🇯🇲 Jawa",
    "sundanese": "🇸🇩 Sunda",
    "malay": "🇲🇾 Malay",
    "thai": "🇹🇭 Thai",
    "vietnamese": "🇻🇳 Vietnamese",
    "hindi": "🇮🇳 Hindi",
    "punjabi": "🇵🇰 Punjabi",
    "arabic": "🇸🇦 Arabic",
    "turkish": "🇹🇷 Turkish",
    "portuguese": "🇵🇹 Portuguese",
    "german": "🇩🇪 German",
    "russian": "🇷🇺 Russian",
    "italian": "🇮🇹 Italian",
    "dutch": "🇳🇱 Dutch",
    "swedish": "🇸🇪 Swedish",
    "norwegian": "🇳🇴 Norwegian",
    "finnish": "🇫🇮 Finnish",
    "polish": "🇵🇱 Polish",
    "greek": "🇬🇷 Greek",
    "latin": "🏛️ Latin",
}

LANGUAGES = list(LANGUAGE_NAMES.keys())

# ── FALLBACK CHAIN ──
# If the requested language is not available, fallback to these languages
LANGUAGE_FALLBACK = {
    "english": ["indonesian"],
    "spanish": ["english", "indonesian"],
    "french": ["english", "indonesian"],
    "korean": ["english", "indonesian"],
    "japanese": ["english", "indonesian"],
    "indonesian": ["english"],
    "javanese": ["indonesian", "english"],
    "sundanese": ["indonesian", "english"],
    "malay": ["indonesian", "english"],
    "thai": ["english", "indonesian"],
    "vietnamese": ["english", "indonesian"],
    "hindi": ["english", "indonesian"],
    "punjabi": ["english", "indonesian"],
    "arabic": ["english", "indonesian"],
    "turkish": ["english", "indonesian"],
    "portuguese": ["english", "indonesian"],
    "german": ["english", "indonesian"],
    "russian": ["english", "indonesian"],
    "italian": ["english", "indonesian"],
    "dutch": ["english", "indonesian"],
    "swedish": ["english", "indonesian"],
    "norwegian": ["english", "indonesian"],
    "finnish": ["english", "indonesian"],
    "polish": ["english", "indonesian"],
    "greek": ["english", "indonesian"],
    "latin": ["english", "indonesian"],
}

# ═══════════════════════════════════════════════════════════════
# LYRIC BANKS — Organized by Genre > Section > Language
# ═══════════════════════════════════════════════════════════════

LYRIC_BANKS = {
    # ═══════════════════════════════════════
    # POP — Universal, catchy, relatable
    # ═══════════════════════════════════════
    "Pop": {
        "nama_lagu": {
            "english": {
                "Sendu (Patah Hati)": ["Never Again", "Broken Hearts", "Half of Me", "Rain Without Color", "Empty Room", "Goodbye Note"],
                "Semangat (Goyang Terus)": ["Good Day", "Keep Moving", "Shine Bright", "Free Spirit", "Chasing Dreams", "Rise Again"],
                "Romantis (Asmara)": ["True Love", "Forever Yours", "First Sight", "Simple Happiness", "Heart Promise"],
                "Satire (Menyindir)": ["Fake Smiles", "Social Game", "Trendy", "They Say"],
                "Spiritual (Religi)": ["Divine Light", "Gratitude", "Homeward", "Best Prayer", "Surrender"],
            },
            "indonesian": {
                "Sendu (Patah Hati)": ["Takkan Kembali", "Separuh Hati", "Luka yang Kupendam", "Hujan Tanpa Warna", "Ruang Rindu", "Cinta Tak Sampai"],
                "Semangat (Goyang Terus)": ["Hari yang Cerah", "Terus Melangkah", "Bersinar", "Bebas", "Mimpi yang KuKejar", "Pesta"],
                "Romantis (Asmara)": ["Cinta Terbaik", "Selamanya Bersamamu", "Pertemuan", "Bahagia Sederhana", "Janji Hati"],
                "Satire (Menyindir)": ["Topeng", "Dunia Palsu", "Sosial Media", "Trend", "Kata Mereka"],
                "Spiritual (Religi)": ["Cahaya Ilahi", "Syukur", "Jalan Pulang", "Doa Terbaik", "Berserah Diri"],
            },
            "javanese": {
                "Sendu (Patah Hati)": ["Wis Ra Ono", "Loro Ati", "Kelangan", "Sepi", "Dahono"],
            },
            "sundanese": {
                "Sendu (Patah Hati)": ["Tara Deui", "Nyieun Nanaon", "Panyawangan"],
            },
        },

        "verse1": {
            "english": {
                "Sendu (Patah Hati)": [
                    "Today I try to smile again\nThough my heart is still in pain\nRemembering all the memories\nThat are now just stories left behind",
                    "You left without a reason\nLeaving a thousand questions\nIn every corner of this room\nYour smile still lingers on",
                    "Another night I find myself\nAwake thinking of you\nThe stars above they seem to know\nHow much I'm missing you tonight",
                ],
                "Semangat (Goyang Terus)": [
                    "Morning sun is shining bright\nA brand new day to start anew\nEvery obstacle I'll face\nWith a smile upon my face",
                    "Wake up and open your eyes\nThe world is waiting out there\nDon't let your doubts and fears\nStop you from chasing your dreams",
                    "Now it's time to shine\nShow the world what you've got\nYou're stronger than you know\nBraver than you think",
                ],
                "Romantis (Asmara)": [
                    "From the first time that I saw you\nThe world felt so brand new\nLike colors I've never seen\nPainting all my days in dreams",
                    "Every moment spent with you\nIs the greatest gift I know\nI'll never let you go\nYou're my everything and more",
                    "Your eyes are like the stars\nLighting up my darkest night\nYour smile is like the sun\nWarming up my soul inside",
                ],
                "Satire (Menyindir)": [
                    "Look at the world through the screen\nEverything seems so pristine\nBut behind the perfect filter\nLies a truth that's much duller",
                    "They're racing against each other\nChasing validation\nIn this temporary world\nWhere self-worth is a competition",
                ],
                "Spiritual (Religi)": [
                    "In the silence I realize\nHow small I really am\nIn Your presence oh my Lord\nJust dust upon the wind",
                    "I knock upon Your mercy's door\nIn prostration in the night\nTears flowing endlessly\nRegretting all my wrongs",
                ],
            },
            "indonesian": {
                "Sendu (Patah Hati)": [
                    "Hari ini ku coba tersenyum\nMeski hatiku masih perih\nMengenang semua kenangan\nYang kini tinggal cerita",
                    "Kau pergi tanpa alasan\nMeninggalkan seribu pertanyaan\nDi setiap sudut ruangan\nMasih terbayang senyumanmu",
                    "Malam ini ku kembali\nTerjaga memikirkanmu\nBintang-bintang seakan tahu\nBetapa rindunya aku",
                ],
                "Semangat (Goyang Terus)": [
                    "Mentari pagi bersinar cerah\nHari baru siap dijalani\nSemua rintangan kan kulewati\nDengan senyuman di hati",
                    "Bangun dan buka matamu\nDunia menanti di depanmu\nJangan biarkan keraguan\nHentikan langkah kakimu",
                    "Ini waktunya bersinar\nTunjukkan pada dunia\nBahwa kau bisa lebih dari\nYang mereka kira selama ini",
                ],
                "Romantis (Asmara)": [
                    "Sejak pertama kulihat dirimu\nDunia terasa berbeda\nSeperti ada warna baru\nYang melukis hari-hariku",
                    "Setiap detik bersamamu\nAdalah anugerah terindah\nTakkan pernah ku biarkan\nKau pergi dari hidupku",
                    "Matamu bagaikan bintang\nTerangi malamku yang kelam\nSenyummu adalah mentari\nHangatkan seluruh jiwa",
                ],
                "Satire (Menyindir)": [
                    "Lihat dunia di layar kaca\nSemua tampak sempurna\nPadahal di baliknya\nBanyak yang tak terlihat",
                    "Mereka berlomba-lomba\nMencari pengakuan\nDi dunia yang fana\nHarga diri dipertaruhkan",
                ],
                "Spiritual (Religi)": [
                    "Dalam sunyi kusadari\nBetapa kecil diriku\nDi hadapan-Mu ya Rabbi\nHanya debu yang tertiup",
                    "Kuketuk pintu rahmat-Mu\nDalam sujud di sepertiga malam\nAir mata mengalir deras\nMenyesali segala khilaf",
                ],
            },
            "javanese": {
                "Sendu (Patah Hati)": [
                    "Wengi iki aku ngenteni\nKowe sing ora bakal bali\nLintang-lintang ing langit\nDadi saksi kelara-laraku",
                    "Sepi iki ngancani\nAti sing tansah kelingan\nKabèh kenangan lawas\nSing tau dadi bagéyan uripku",
                    "Mbiyen koe neng kene\nSaiki koe wis ra ono\nKari sepi lan eluh\nSing tansah nelesi pipi",
                ],
                "Semangat (Goyang Terus)": [
                    "Padhangé srengéngé ésuk\nNggawa semangat anyar\nKabèh alangan bakal tak lakoni\nKanthi esem neng ati",
                ],
                "Romantis (Asmara)": [
                    "Wiwit pisan ndeleng sliramu\nAti iki krasa beda\nKaya ana warna anyar\nSing nggambar uripku",
                ],
            },
            "sundanese": {
                "Sendu (Patah Hati)": [
                    "Peuting ieu kuring nganti\nKa anjeun nu moal balik deui\nBéntang-béntang di langit\nJadi saksi kasedih kuring",
                    "Tiiseun ieu ngiringan\nAti nu tara poho\nKabéh kenangan baheula\nNu kungsi jadi bagian hirup",
                ],
                "Semangat (Goyang Terus)": [
                    "Panon poe isuk bersinar\nPoé anyar siap dijalanan\nKabéh halangan bakal kulewatan\nKalawan senyum dina haté",
                ],
            },
        },

        "verse2": {
            "english": {
                "Sendu (Patah Hati)": [
                    "I write down all the stories\nAbout the love you left behind\nLet time be the healer\nOf all these wounds inside",
                    "The more I try to forget\nThe stronger your memory grows\nMaybe I should just accept\nThat you're no longer mine",
                ],
                "Semangat (Goyang Terus)": [
                    "There's no such thing as giving up\nIn the dictionary of life\nKeep walking and keep fighting\nUntil your goal is in sight",
                    "Together with our friends\nWe'll shape our future bright\nNothing is impossible\nWhen we stand as one",
                ],
                "Romantis (Asmara)": [
                    "You're like a melody\nPlaying softly in my heart\nEvery line of this song\nIs a declaration of my love",
                    "Hold my hand my dear\nLet's face the world together\nNothing can come between\nA love that's true and strong",
                ],
            },
            "indonesian": {
                "Sendu (Patah Hati)": [
                    "Kutulis semua cerita\nTentang cinta yang kau tinggal\nBiarlah waktu yang sembuhkan\nSemua luka yang ada",
                    "Semakin ku mencoba melupakan\nSemakin kuat bayangmu\nMungkin ku harus terima\nKau tak lagi milikku",
                ],
                "Semangat (Goyang Terus)": [
                    "Tak ada kata menyerah\nDalam kamus hidup ini\nTerus berjalan dan berjuang\nSampai tujuan tergapai",
                    "Bersama kawan-kawan\nKita rajut masa depan\nTak ada yang tak mungkin\nBila kita bersatu padu",
                ],
                "Romantis (Asmara)": [
                    "Kau bagaikan melodi\nYang selalu ku dengar dalam hati\nSetiap bait lirik ini\nAdalah ungkapan cintaku sejati",
                    "Pegang erat tanganku sayang\nKita hadapi dunia bersama\nTak ada yang bisa pisahkan\nCinta yang tulus dan setia",
                ],
            },
            "javanese": {
                "Sendu (Patah Hati)": [
                    "Tak tulis kabeh cerito\nBabagan tresno sing mbok tinggal\nMugo-mugo wektu sing nambani\nKabeh loro sing ono neng ati",
                    "Saya tak coba nglalekne\nSaya kuwat kenangan iki\nMungkin aku kudu trimo\nKoe wis dudu batinku",
                ],
            },
            "sundanese": {
                "Sendu (Patah Hati)": [
                    "Kuring nulis sakabéh carita\nNgeunaan cinta nu ditinggalkeun\nMuga-muga waktu nu nyageurkeun\nKabéh tatu nu aya",
                ],
            },
        },

        "reff": {
            "english": {
                "Sendu (Patah Hati)": [
                    "And I won't come back (huu...)\nTo a love that's dead and gone\nLet it all fade away\nLike rain in the summer haze\nLost beneath the ground...",
                    "Never come back to me again (huu...)\nLet me be alone\nHealing this wounded heart\nThat you left behind\nWithout a care...",
                    "Half of my heart has gone away (huu...)\nLeaving just a hollow space\nI try so hard to stand\nThough my legs are weak\nWithout you by my side...",
                ],
                "Semangat (Goyang Terus)": [
                    "Hey! Get up and join along!\nThe world is ours to conquer\nNever give up, never back down\nTogether we can!\nEverything will be alright in time!",
                    "Keep moving forward (hey!)\nNo need to doubt\nBelieve in yourself\nYou can do it!\nShine bright like the stars above!",
                ],
                "Romantis (Asmara)": [
                    "Forever I am yours (huu...)\nUntil the stars no longer shine\nYou and I together\nLiving love eternally\nNever to be parted...",
                    "You're the most beautiful love (huu...)\nI've ever had in my life\nI won't let you slip away\nYou mean everything to me\nForever...",
                ],
            },
            "indonesian": {
                "Sendu (Patah Hati)": [
                    "Dan aku takkan kembali (huu...)\nPada cinta yang telah mati\nBiarlah semua berlalu\nSeperti hujan di musim kemarau\nYang hilang ditelan bumi...",
                    "Jangan pernah kau kembali (huu...)\nBiarkan ku sendiri\nMenyembuhkan luka hati\nYang kau tinggal pergi\nTanpa peduli...",
                    "Separuh hatiku telah pergi (huu...)\nMeninggalkan sisa-sisa mimpi\nKu coba untuk bertahan\nMeski rapuh kaki melangkah\nTanpa pegangan...",
                ],
                "Semangat (Goyang Terus)": [
                    "Hey! Ayo bangkit bersama!\nDunia menanti kita\nJangan pernah menyerah\nKita pasti bisa!\nSemua kan indah pada waktunya!",
                    "Terus melangkah maju (hey!)\nTak perlu ragu\nPercaya pada dirimu\nKau mampu!\nBersinar terang bagai bintang!",
                ],
                "Romantis (Asmara)": [
                    "Selamanya aku milikmu (huu...)\nHingga bintang tak lagi bersinar\nKau dan aku bersama\nMenjalani cinta selamanya\nTakkan pernah terpisahkan...",
                    "Kaulah cinta terindah (huu...)\nYang pernah kumiliki\nTakkan kubiarkan kau pergi\nKau segalanya bagiku\nSelamanya...",
                ],
            },
            "javanese": {
                "Sendu (Patah Hati)": [
                    "Tresno iki sebates mimpi (huu...)\nCintaku mung ning iman\nKowe lungo ninggalne loro\nSing tak pendem ning njero dodo\nNganti saklawase...",
                    "Roso iki ra bakal ilang (huu...)\nSenajan kowe wis ra ono\nAku tetep ngenteni kowe\nSenajan ati remuk\nDadi sewu keping...",
                ],
            },
            "sundanese": {
                "Sendu (Patah Hati)": [
                    "Cinta ieu saukur dina ngimpi (huu...)\nKanyaah kuring ngan dina bayangan\nAnjeun angkat ninggalkeun nyeri\nNu kuring pendem jero hate\nSalamina...",
                ],
            },
        },

        "bridge": {
            "english": {
                "Sendu (Patah Hati)": [
                    "Sometimes I ask the passing time\nWill everything be alright\nMaybe this is for the best\nEven though my heart says no",
                    "Maybe I should let it go\nAccept it all as it is\nThough the pain still lingers on\nLet time be the healer",
                ],
                "Semangat (Goyang Terus)": [
                    "Nothing good comes easy\nEverything takes time\nEnjoy the journey\nBecause the result never betrays the effort",
                ],
                "Romantis (Asmara)": [
                    "In my eyes there's only you\nIn my heart there's only love\nUntil the end I'll be faithful\nKeeping our love safe and true",
                ],
            },
            "indonesian": {
                "Sendu (Patah Hati)": [
                    "Kadang ku bertanya pada waktu\nApakah semua akan baik-baik saja\nMungkin ini yang terbaik\nMeski hati berkata tidak",
                    "Mungkin ku harus ikhlas\nMenerima semuanya\nMeski sakit ini masih terasa\nBiarlah waktu yang sembuhkan",
                ],
                "Semangat (Goyang Terus)": [
                    "Tak ada yang instan\nSemua butuh proses\nNikmati perjuangan ini\nKarena hasil tak akan mengkhianati usaha",
                ],
                "Romantis (Asmara)": [
                    "Di mataku hanya ada dirimu\nDi hatiku hanya untukmu\nSampai kapan pun aku setia\nMenjaga cinta kita bersama",
                ],
            },
            "javanese": {
                "Sendu (Patah Hati)": [
                    "Kadang tak takon karo wektu\nApa kabeh bakal apik-apik wae\nMungkin iki sing paling apik\nSenajan ati ngomong ora",
                ],
            },
        },

        "breakdown": {
            "english": {
                "Sendu (Patah Hati)": ["I'm here... waiting... in silence...\nWithout you by my side..."],
                "Semangat (Goyang Terus)": ["Come on! Come on! Come on!\nShake it! Shake it! Shake it!\nNever give up!"],
                "Romantis (Asmara)": ["Forever... forever...\nYou and me... together..."],
            },
            "indonesian": {
                "Sendu (Patah Hati)": ["Aku di sini... menanti... dalam sepi...\nTanpa kau di sisi..."],
                "Semangat (Goyang Terus)": ["Ayo! Ayo! Ayo!\nGoyang! Goyang! Goyang!\nJangan pernah berhenti!"],
                "Romantis (Asmara)": ["Selamanya... selamanya...\nKau dan aku... bersama..."],
            },
            "javanese": {
                "Sendu (Patah Hati)": ["Kene aku... ngenteni... neng sepi...\nTanpa koe neng sisi..."],
            },
        },

        "outro": {
            "english": ["Slowly everything fades away...\n*(Like the wind that blows and disappears)*", "I let it all go...\n*(And life goes on)*", "Forever... \n*(In beautiful memories)*"],
            "indonesian": ["Perlahan semua berlalu...\n*(Seperti angin yang berhembus pergi)*", "Ku ikhlaskan semua...\n*(Dan hidup terus berjalan)*", "Selamanya... \n*(Dalam kenangan yang indah)*"],
            "javanese": ["Kabeh ilang mbacut...\n*(Koyo angin sing mampir banjur lunga)*", "Tak lilo kabeh...\n*(Urip terus mlaku)*"],
        },
    },

    # ═══════════════════════════════════════
    # DANGDUT — Full multilingual
    # ═══════════════════════════════════════
    "Dangdut": {
        "nama_lagu": {
            "english": {
                "Sendu (Patah Hati)": ["Love in Vain", "Bitter Tears", "Memories", "Broken Dream", "Fading Away"],
                "Semangat (Goyang Terus)": ["Let's Dance", "Celebration", "Joyful Night", "Move Your Feet", "Groove Together"],
                "Romantis (Asmara)": ["Eternal Love", "You and Me", "My Darling", "Sweetheart", "Forever"],
            },
            "indonesian": {
                "Sendu (Patah Hati)": ["Tresno Sebatas Mimpi", "Mendem Rindu", "Loro Ati", "Tangise Hati", "Mung Siso Kenangan"],
                "Semangat (Goyang Terus)": ["Goyang Terus", "Maju Indonesia", "Gemoy", "Bersama Kita Bisa", "Gebyar-Gebyar"],
                "Romantis (Asmara)": ["Cinta Sejati", "Kowe Lan Aku", "Selamanya", "Pelukan Terakhir", "Janji Ati"],
            },
            "javanese": {
                "Sendu (Patah Hati)": ["Tresno Sebatas Mimpi", "Mendem Rindu", "Loro Ati", "Tangise Hati", "Mung Siso Kenangan"],
                "Semangat (Goyang Terus)": ["Goyang Terus", "Gemoy", "Gebyar-Gebyar", "Maju Jeprut"],
                "Romantis (Asmara)": ["Kowe Lan Aku", "Selawase", "Mung Siji", "Janji Ati"],
            },
            "sundanese": {
                "Sendu (Patah Hati)": ["Tresna Saibarat Ngimpi", "Sedih Peuting", "Mikiran Manéh"],
                "Semangat (Goyang Terus)": ["Goyang Wae", "Babarengan", "Suka Cita"],
                "Romantis (Asmara)": ["Maneh jeung Kuring", "Salamina", "Tresna Suci"],
            },
        },
        "verse1": {
            "english": {
                "Sendu (Patah Hati)": [
                    "Tonight I lay awake again\nRemembering your face that's gone\nThe stars up in the sky\nSeem to know the pain I hide",
                ],
                "Semangat (Goyang Terus)": [
                    "The rhythm takes control tonight\nEverybody dance along\nLet the music fill your soul\nForget your worries one and all",
                ],
            },
            "indonesian": {
                "Sendu (Patah Hati)": [
                    "Malam ini ku terjaga lagi\nMengenang wajahmu yang pergi\nBintang di langit seakan berbicara\nTentang cinta yang tak pernah nyata",
                    "Kugenggam erat kenangan lama\nSisa tawa yang kau tinggalkan\nDi sudut hati masih tersimpan\nRindu yang tak kunjung padam",
                ],
                "Semangat (Goyang Terus)": [
                    "Mentari pagi bersinar cerah\nSemangat membara di dada\nAyo semua bergoyang\nBersama kita raih bahagia",
                ],
            },
            "javanese": {
                "Sendu (Patah Hati)": [
                    "Wengi iki takon berjuang\nKelingan raimu sing adoh\nLintang-lintang nduwur kono\nSemoyo ngerti laramu ati",
                    "Tak genggem kenceng kenangan lawas\nSisa tawamu sing mbiyen\nNeng pojok ati isih kesimpen\nRindu sing ora tau ilang",
                ],
                "Semangat (Goyang Terus)": [
                    "Srengenge esuk padang\nSemangat mbrongot neng dada\nAyo kabeh pada goyang\nBebarengan ngudi bahagia",
                ],
                "Romantis (Asmara)": [
                    "Wiwit pisan ndeleng sliramu\nAti iki krasa beda\nKoyo ono warna anyar\nSing nggambar uripku",
                ],
            },
            "sundanese": {
                "Sendu (Patah Hati)": [
                    "Peuting ieu kuring nganti\nNgelingan beungeut anjeun nu jauh\nBéntang-béntang di langit\nSigana nyaho kasedih haté",
                ],
                "Semangat (Goyang Terus)": [
                    "Panon poé isuk bersinar\nSemangat ngagedur dina dada\nHayu urang goyang babarengan\nNgahontal kabagjaan",
                ],
            },
        },
        "reff": {
            "indonesian": [
                "Tresno iki sebates mimpi (huu...)\nCintaku hanya dalam angan\nKowe lungo ninggalke lara\nSing tak pendem ning njero dodo\nNganti saklawase...",
                "Roso iki ra bakal ilang (huu...)\nSenajan kowe wis ra ono\nAku tetep ngenteni\nSenajan ati iki remuk dadi sewu...",
            ],
            "javanese": [
                "Tresno iki sebates mimpi (huu...)\nCintaku mung ning iman\nKowe lungo ninggalne loro\nSing tak pendem ning njero dodo...",
                "Roso iki ra bakal ilang (huu...)\nSenajan kowe wis ra ono\nAku tetep ngenteni kowe\nSenajan ati remuk dadi sewu...",
            ],
            "sundanese": [
                "Tresna ieu saukur ngimpi (huu...)\nCinta kuring ngan ukur dina bayangan\nAnjeun angkat ninggalkeun nyeri\nNu kuring pendem jero hate...",
            ],
            "english": [
                "This love is just a dream (huu...)\nMy love only in imagination\nYou left me with this pain\nI bury deep inside my chest\nForever and always...",
            ],
        },
        "verse2": {
            "indonesian": [
                "Jalan hidup telah kau pilih\nDia yang ada di sampingmu kini\nAku hanya bayangan bisu\nMenahan lara tanpa suara",
            ],
            "javanese": [
                "Urip koe wis mbok pilih\nDeweke sing neng sampingmu saiki\nAku mung bayangan bisu\nNahan loro tanpa suara",
            ],
        },
        "bridge": {
            "indonesian": ["Kadang ku bertanya pada Tuhan\nKenapa cinta harus bertemu\nBila akhirnya hanya perih\nYang tersisa di hati"],
            "javanese": ["Kadang tak takon marang Gusti\nKenyang tresno kudu ketemu\nNek akhire mung loro\nSing turah neng ati"],
            "english": ["Sometimes I ask the Lord\nWhy must love ever meet\nWhen in the end there's only pain\nThat lingers in this heart"],
        },
        "breakdown": {
            "indonesian": ["Aku ikhlas... aku pasrah...\nBiarlah kau bahagia di sana..."],
            "javanese": ["Tak lilo... tak pasrah...\nMugo koe bahagia neng kono..."],
            "sundanese": ["Kuring ikhlas... kuring pasrah...\nMuga anjeun bahagia di ditu..."],
        },
        "outro": {
            "indonesian": ["Tresno... sebatas mimpi...\n*(Tablanya meredup seperti langkah menjauh)*"],
            "javanese": ["Tresno... mung sebatas mimpi...\n*(Kendange meredup koyo langkah sing adoh)*"],
            "sundanese": ["Tresna... saukur ngimpi...\n*(Ketipung beberesih kawas léngkah nu ngajauhan)*"],
            "english": ["This love... just a dream...\n*(The tabla fades like footsteps walking away)*"],
        },
    },

    # ═══════════════════════════════════════
    # HIP-HOP / RAP — English primary, Indo secondary
    # ═══════════════════════════════════════
    "Hip-Hop / Rap": {
        "nama_lagu": {
            "english": {
                "Sendu (Patah Hati)": ["Heartbreak Flow", "Tears on the Beat", "Lost in the City", "Broken Rhymes", "Rainy Dayz"],
                "Semangat (Goyang Terus)": ["Rise Up", "Hustle Hard", "On Top", "Victory Lap", "Grind Mode"],
            },
            "indonesian": {
                "Sendu (Patah Hati)": ["Air Mata Beat", "Hilang Arah", "Rindu Ibukota", "Luka di Lirik"],
                "Semangat (Goyang Terus)": ["Bangkit Bro!", "Gas Terus", "Puncak", "Kita Menang"],
            },
        },
        "verse1": {
            "english": {
                "Sendu (Patah Hati)": [
                    "Yeah... another lonely night\nThinking 'bout you under the moonlight\nYou said forever, but forever ain't that long\nNow I'm sitting here writing this sad song",
                ],
                "Semangat (Goyang Terus)": [
                    "Yeah! Time to shine, no more waiting\nDreams in my eyes, never fading\nI been grinding every single day\nNothing's gonna stand in my way",
                ],
            },
            "indonesian": {
                "Sendu (Patah Hati)": [
                    "Yeah... malam lain yang sepi\nMikir lo, bikin hati perih\nLo bilang slalu, tapi slalu itu palsu\nSekarang gua nulis lirik sedih buat lo",
                ],
                "Semangat (Goyang Terus)": [
                    "Yo! Udah waktunya bersinar\nMimpi di mata, gak bakal pudar\nGua kerja keras tiap hari\nGak ada yang bisa halangin mimpi",
                ],
            },
        },
        "reff": {
            "english": [
                "Tears on the beat (yeah, yeah)\nHeartbreak complete\nI gave you my all\nBut you made me fall\nNow I'm standing alone...",
            ],
            "indonesian": [
                "Air mata di beat (yeah, yeah)\nPatah hati komplit\nGua kasih semua\nTapi lo tinggal pergi\nSekarang gua sendiri...",
            ],
        },
        "breakdown": {
            "english": ["Yeah... yeah...\nSometimes love just ain't enough...\nAnd that's just life..."],
            "indonesian": ["Yeah... yeah...\nCinta kadang emang gak cukup...\nHidup emang gitu..."],
        },
        "outro": {
            "english": ["*(Beat fades out... mic drop...)*", "*(Echoing into the night... peace out)*"],
            "indonesian": ["*(Beat meredup... mic jatuh...)*"],
        },
    },

    # ═══════════════════════════════════════
    # ROCK — English & Indonesian
    # ═══════════════════════════════════════
    "Rock": {
        "nama_lagu": {
            "english": {
                "Sendu (Patah Hati)": ["Shattered", "Endless Storm", "Broken Glass", "Fading Light", "Drowning"],
                "Semangat (Goyang Terus)": ["Ignite", "Free", "We Rise", "Rebel Soul", "Victory"],
            },
            "indonesian": {
                "Sendu (Patah Hati)": ["Hancur", "Badai Tanpa Akhir", "Luka Terdalam", "Gelap", "Tenggelam"],
                "Semangat (Goyang Terus)": ["Kobarkan Api", "Merdeka", "Kita Bisa", "Batu Karang", "Pemberontak"],
            },
        },
        "verse1": {
            "english": {
                "Sendu (Patah Hati)": [
                    "The world has turned so dark\nSince the day you left my heart\nThere's no more light to guide my way\nOnly shadows where you used to stay",
                ],
                "Semangat (Goyang Terus)": [
                    "Rise up from the ashes\nWe start our revolution\nNothing's gonna stop us now\nWe were born to break the chains",
                ],
            },
            "indonesian": {
                "Sendu (Patah Hati)": [
                    "Dunia terasa gelap\nSejak kau tinggalkan aku\nTak ada lagi cahaya\nYang bisa menerangi",
                ],
                "Semangat (Goyang Terus)": [
                    "Bangkit dari keterpurukan\nKita mulai perlawanan\nTak akan ada yang bisa\nHentikan langkah kita",
                ],
            },
        },
        "reff": {
            "english": [
                "And I'm shattered! (wooah!)\nLike broken glass upon the floor\nCan't go back to how we were\nLike before...\nYou left me without a word!",
            ],
            "indonesian": [
                "Dan aku hancur! (wooah!)\nSeperti kaca yang pecah\nTak bisa kembali lagi\nSeperti semula...\nKau pergi tanpa kata!",
            ],
        },
        "breakdown": {
            "english": ["Gone... broken... all faded...\nAll that's left is... silence..."],
            "indonesian": ["Pergi... hilang... semua sirna...\nYang tersisa hanyalah... sepi..."],
        },
        "outro": {
            "english": ["*(Guitar fades into feedback...)*", "*(Distortion fades... like a dream at dawn)*"],
            "indonesian": ["*(Suara gitar meredup...)*", "*(Distorsi memudar... seperti mimpi di pagi hari)*"],
        },
    },

    # ═══════════════════════════════════════
    # EDM / DANCE — English primary
    # ═══════════════════════════════════════
    "EDM / Dance": {
        "nama_lagu": {
            "english": {
                "Sendu (Patah Hati)": ["Echoes of You", "Fading Light", "Lost Frequencies", "Empty Club", "Last Dance"],
                "Semangat (Goyang Terus)": ["Rise Up", "Infinite", "Drop the Beat", "Festival Anthem", "Together"],
            },
        },
        "verse1": {
            "english": {
                "Sendu (Patah Hati)": [
                    "In the silence of the night\nI hear your echo in the light\nOf a thousand burning stars\nLeaving scars upon my heart",
                ],
                "Semangat (Goyang Terus)": [
                    "Can you feel the energy rising\nIn the air, electrifying\nHands up high, we're taking over\nTonight we're climbing even higher",
                ],
            },
        },
        "reff": {
            "english": {
                "Sendu (Patah Hati)": [
                    "In the echo of the night (huu...)\nI'm dancing with the fading light\nMissing you in every beat\nMy heart can't take the heat\nWithout you here tonight...",
                ],
                "Semangat (Goyang Terus)": [
                    "We rise up! (let's go!)\nHigher than the atmosphere!\nWe can't stop!\nLet the rhythm take us there!\nThis is our night! Forever!",
                ],
            },
        },
        "breakdown": {
            "english": {
                "Sendu (Patah Hati)": ["Echo... echo... fading out...\nLike you did from my life..."],
                "Semangat (Goyang Terus)": ["Drop it! Drop it!\nEverybody jump!"],
            },
        },
        "outro": {
            "english": ["*(Beat fades with reverb... echoing into silence)*"],
        },
    },
}

# ── FALLBACK BANKS ──
# Untuk bahasa/genre yang tidak punya konten spesifik

FALLBACK_NAMES = {
    "english": {
        "Sendu (Patah Hati)": ["Goodbye", "Tears", "Wounds", "Gone", "Solitude", "Memories"],
        "Semangat (Goyang Terus)": ["Rise", "Celebrate", "Joy", "Fly", "Light", "Victory"],
        "Romantis (Asmara)": ["Love", "Affection", "Longing", "Darling", "Love Light", "Together"],
        "Satire (Menyindir)": ["Irony", "Masks", "Stage", "They Say", "Reality"],
        "Spiritual (Religi)": ["Gratitude", "Prayer", "Faith", "Guidance", "Divine Light"],
    },
    "indonesian": {
        "Sendu (Patah Hati)": ["Selamat Tinggal", "Air Mata", "Luka", "Pergi", "Sepi", "Kenangan"],
        "Semangat (Goyang Terus)": ["Bangkit", "Pesta", "Gembira", "Terbang", "Cahaya", "Menang"],
        "Romantis (Asmara)": ["Cinta", "Kasih", "Rindu", "Sayang", "Cahaya Cinta", "Bersama"],
        "Satire (Menyindir)": ["Ironi", "Topeng", "Panggung", "Kata Orang", "Realita"],
        "Spiritual (Religi)": ["Syukur", "Doa", "Iman", "Hidayah", "Cahaya Ilahi"],
    },
    "javanese": {
        "Sendu (Patah Hati)": ["Wis Ra Ono", "Loro Ati", "Kelangan", "Dahono"],
        "Semangat (Goyang Terus)": ["Maju", "Goyang", "Padang", "Menang"],
        "Romantis (Asmara)": ["Tresno", "Kasmaran", "Slamanya"],
    },
    "sundanese": {
        "Sendu (Patah Hati)": ["Tara Deui", "Nyieun Nanaon", "Panyawangan"],
        "Semangat (Goyang Terus)": ["Hudang", "Goyang", "Pesta"],
        "Romantis (Asmara)": ["Tresna", "Bogoh", "Salamina"],
    },
}

FALLBACK_LYRICS = {
    "verse2": {
        "english": {
            "Sendu (Patah Hati)": [
                "I try to walk away now\nFrom all that we've been through\nEach step feels like a mountain\nWhen every part of me still wants you",
                "Days go by so slowly\nMemories fade like photographs\nI'm learning how to let go\nOne breath at a time",
                "Maybe you were just a lesson\nA chapter in my life\nI'll keep the good and cherish\nAll the joy you gave to me",
            ],
            "Semangat (Goyang Terus)": [
                "I wake up every morning\nWith fire in my soul\nNothing's gonna stop me now\nI'm ready for the fight",
                "Each day is a new beginning\nA chance to make things right\nI'll push through every barrier\nAnd reach for the sky",
            ],
            "Romantis (Asmara)": [
                "In every breath I take\nI feel your love so deep\nYou're the reason for my smile\nThe promise that I keep",
                "Your voice is like a whisper\nThat calms my restless heart\nI'll love you more each day\nUntil the end of time",
            ],
            "Satire (Menyindir)": [
                "Look around and tell me\nWhat do you really see\nEveryone wearing masks\nHiding who they truly are",
            ],
            "Spiritual (Religi)": [
                "In prostration I find peace\nIn prayer I find my way\nGuide me O Lord above\nTo the truth that will not fade",
            ],
        },
        "indonesian": {
            "Sendu (Patah Hati)": [
                "Kucoba untuk melangkah pergi\nDari semua yang kita lalui\nSetiap langkah terasa berat\nSaat sebagian diriku masih inginkan kau",
                "Hari-hari berlalu perlahan\nKenangan memudar bagai foto\nAku belajar untuk melepaskan\nPerlahan namun pasti",
            ],
            "Semangat (Goyang Terus)": [
                "Ku bangun setiap pagi\nDengan semangat membara\nTak ada yang bisa hentikan\nAku siap berjuang",
            ],
            "Romantis (Asmara)": [
                "Di setiap hembus nafas ku rasakan cintamu\nKau alasan ku tersenyum\nJanji yang ku jaga selalu",
            ],
        },
        "javanese": {
            "Sendu (Patah Hati)": [
                "Tak coba mingkuh saiki\\nSaka kabeh sing wis tak lalui\\nSaben langkah koyo gunung\\nNalika ati isih kelingan sliramu",
            ],
        },
        "sundanese": {
            "Sendu (Patah Hati)": [
                "Kuring nyoba leumpang aduh\\nTina kabéh nu geus dilalui\\nTiap léngkah beurat pisan\\nWaktu haté masih inget ka anjeun",
            ],
        },
    },
    "verse1": {
        "english": {
            "Sendu (Patah Hati)": [
                "Here I stand alone\nRemembering all that's gone\nMy heart is full of questions\nWithout a single answer",
                "Loneliness greets me today\nWithout you by my side\nEverything feels empty\nSince the day you left my life",
            ],
            "Semangat (Goyang Terus)": [
                "Today is our day\nFull of joy and celebration\nLet's come together\nAnd celebrate every victory",
                "Wake up and be excited\nThe world is waiting for you\nThere's no time for doubt\nToday is ours to take",
            ],
            "Romantis (Asmara)": [
                "From the first moment we met\nMy heart has never stopped racing\nThere's something different\nWhen you're here next to me",
            ],
        },
        "indonesian": {
            "Sendu (Patah Hati)": [
                "Di sini aku berdiri\nMengenang semua yang pergi\nHatiku penuh tanya\nTanpa jawab yang pasti",
                "Sepi menyapa pagi ini\nTanpa kamu di sisi\nSemua terasa hampa\nSejak kau tinggalkan aku",
            ],
            "Semangat (Goyang Terus)": [
                "Hari ini hari kita\nPenuh dengan suka cita\nMari kita rayakan\nSemua kemenangan",
                "Bangun dan bersemangatlah\nDunia menanti kita\nTak ada waktu untuk ragu\nHari ini milik kita",
            ],
        },
        "javanese": {
            "Sendu (Patah Hati)": [
                "Neng kene aku ngadek dewe\nKelingan kabeh sing ilang\nAtiku kebak pitakon\nTanpa jawaban sing pasti",
            ],
        },
        "sundanese": {
            "Sendu (Patah Hati)": [
                "Di dieu kuring nangtung sorangan\nNgelingan kabéh nu leungit\nHaté pinuh ku pananya\nTanpa jawaban nu pasti",
            ],
        },
    },
    "reff": {
        "english": {
            "Sendu (Patah Hati)": [
                "Goodbye my love (huu...)\nI let it all go\nThough my heart is breaking\nI must keep going\nWithout you anymore...",
            ],
            "Semangat (Goyang Terus)": [
                "Come on everybody rise up! (hey!)\nShow the world what you've got!\nWe can overcome\nAny obstacle ahead!\nTogether we will win!",
            ],
            "Romantis (Asmara)": [
                "This love is for you (huu...)\nForever only you\nNo one can ever\nTake your place\nIn my heart eternally...",
            ],
        },
        "indonesian": {
            "Sendu (Patah Hati)": [
                "Selamat tinggal cinta (huu...)\nKu ikhlaskan semua\nMeski hati ini hancur\nTapi ku harus bertahan\nTanpa dirimu lagi...",
            ],
            "Semangat (Goyang Terus)": [
                "Ayo bangkit semua! (hey!)\nTunjukkan pada dunia\nBahwa kita bisa\nMelampaui semua rintangan!\nBersama kita menang!",
            ],
            "Romantis (Asmara)": [
                "Cinta ini untukmu (huu...)\nSelamanya hanya untukmu\nTak kan ada yang bisa\nMenggantikan dirimu\nDi hatiku selamanya...",
            ],
        },
        "javanese": {
            "Sendu (Patah Hati)": [
                "Wis tak lilo kabeh (huu...)\nSenajan ati iki loro\nNanging aku kudu kuat\nTanpa koe neng kene\nSaklawase...",
            ],
        },
        "sundanese": {
            "Sendu (Patah Hati)": [
                "Kuring ikhlas (huu...)\nSanajan haté ieu nyeri\nTapi kuring kudu kuat\nTanpa anjeun di ditu\nSalamina...",
            ],
        },
    },
    "breakdown": {
        "english": {
            "Sendu (Patah Hati)": ["Let go... let go...\nThough it hurts inside..."],
            "Semangat (Goyang Terus)": ["Come on! Come on! Come on!\nKeep that spirit alive!"],
            "Romantis (Asmara)": ["Forever...\nYou in my heart..."],
        },
        "indonesian": {
            "Sendu (Patah Hati)": ["Ikhlas... ikhlas...\nWalau perih di hati..."],
            "Semangat (Goyang Terus)": ["Ayo! Ayo! Ayo!\nSemangat terus!"],
            "Romantis (Asmara)": ["Selamanya...\nKau di hatiku..."],
        },
        "javanese": {
            "Sendu (Patah Hati)": ["Lilo... lilo...\nSenajan loro neng ati..."],
        },
        "sundanese": {
            "Sendu (Patah Hati)": ["Ikhlas... ikhlas...\nSanajan nyeri dina haté..."],
        },
    },
    "outro": {
        "english": ["*(Slowly fading away... like a dream at dawn)*", "*(Letting go... with memories that remain)*"],
        "indonesian": ["*(Perlahan menghilang... seperti mimpi di pagi hari)*", "*(Fading out... dengan kenangan yang tersisa)*", "*(Semua kembali sunyi...)*"],
        "javanese": ["*(Mlaku adoh... koyo ngimpi ing wayah esuk)*"],
        "sundanese": ["*(Leungit lalaunan... kawas ngimpi isuk-isuk)*"],
    },
}


# ═══════════════════════════════════════════
# HELPER FUNCTIONS
# ═══════════════════════════════════════════

def get_lyric_bank(genre_name, mood_key, language="indonesian"):
    """
    Ambil bank lirik untuk genre + mood + bahasa tertentu.
    ALL content is stored under the REQUESTED language key, so
    _get_bank_item() always finds it directly — no language mismatch.
    Uses FALLBACK_LYRICS for sections missing in the genre bank.
    """
    specific = LYRIC_BANKS.get(genre_name)
    if not specific:
        specific = {}

    result_bank = {"nama_lagu": {}, "verse1": {}, "verse2": {}, "reff": {}, "bridge": {},
                   "breakdown": {}, "outro": {}}

    fallbacks = LANGUAGE_FALLBACK.get(language, ["indonesian", "english"])

    # Build a result bank — always store under the REQUESTED language key
    for section in result_bank.keys():
        section_data = specific.get(section, {})

        # 1) Try requested language in genre bank
        if language in section_data:
            result_bank[section][language] = section_data[language]
            continue

        # 2) Try FALLBACK_LYRICS in REQUESTED language (same language, generic)
        fallback_section = FALLBACK_LYRICS.get(section, {})
        if language in fallback_section:
            result_bank[section][language] = fallback_section[language]
            continue

        # 3) Try fallback languages in genre bank — store under REQUESTED key
        found = False
        for fb_lang in fallbacks:
            if fb_lang in section_data:
                result_bank[section][language] = section_data[fb_lang]
                found = True
                break
        if found:
            continue

        # 4) Try FALLBACK_LYRICS in fallback languages
        for fb_lang in fallbacks:
            if fb_lang in fallback_section:
                result_bank[section][language] = fallback_section[fb_lang]
                found = True
                break
        if found:
            continue

        # 5) Absolute last resort — any content from genre bank
        for any_lang, content in section_data.items():
            result_bank[section][language] = content
            found = True
            break

    return result_bank


def has_language_content(genre_name, lang):
    """Cek apakah genre punya konten untuk bahasa tertentu."""
    specific = LYRIC_BANKS.get(genre_name)
    if not specific:
        return False
    for section in ["verse1", "reff"]:
        section_data = specific.get(section, {})
        if lang in section_data:
            return True
    return False


def get_supported_languages(genre_name):
    """Ambil daftar bahasa yang didukung untuk genre tertentu."""
    specific = LYRIC_BANKS.get(genre_name)
    if not specific:
        return ["indonesian", "english"]

    langs = set()
    for section_data in specific.values():
        if isinstance(section_data, dict):
            for lang in section_data.keys():
                if lang in LANGUAGE_NAMES:
                    langs.add(lang)
    return sorted(langs, key=lambda l: ["english", "indonesian", "javanese", "sundanese"].index(l) if l in ["english", "indonesian", "javanese", "sundanese"] else 99)
