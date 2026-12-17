import tkinter as tk
from tkinter import messagebox
import json
import os
import random

# ==================================================
# WORDORA - LANGUAGE LEARNING STUDIO
# ==================================================

BG = "#FFF9F5"
WHITE = "#FFFFFF"
PLUM = "#302044"
LAVENDER = "#C9B3F5"
LILAC = "#F0E8FF"
PINK = "#F9DCE8"
CORAL = "#FFB5B5"
PEACH = "#FFE8D5"
TEXT = "#38274D"
MUTED = "#887D94"
BORDER = "#F0E2ED"

DATA_FILE = "wordora_progress.json"

LANGUAGES = {
    "Korean": {
        "flag": "🇰🇷",
        "words": [
            ("안녕하세요", "Annyeonghaseyo", "Hello"),
            ("감사합니다", "Gamsahamnida", "Thank you"),
            ("사랑", "Sarang", "Love"),
            ("물", "Mul", "Water"),
            ("친구", "Chingu", "Friend"),
            ("학교", "Hakgyo", "School"),
            ("음식", "Eumsik", "Food"),
            ("행복", "Haengbok", "Happiness"),
            ("고양이", "Goyangi", "Cat"),
            ("책", "Chaek", "Book")
        ],
        "grammar": [
            ("이에요 / 예요",
             "These are polite forms of 'am/is'. Use 이에요 after a consonant and 예요 after a vowel.",
             "학생이에요 = I am a student."),

            ("은 / 는",
             "These particles mark the topic of a sentence.",
             "저는 학생이에요 = I am a student."),

            ("을 / 를",
             "These particles mark the object of a sentence.",
             "물을 마셔요 = I drink water.")
        ],
        "story": [
            ("안녕하세요!", "Hello!", ["안녕하세요", "감사합니다", "물"]),
            ("커피 주세요.", "Coffee, please.", ["커피", "학교", "친구"]),
            ("감사합니다!", "Thank you!", ["감사합니다", "사랑", "책"])
        ]
    },

    "Spanish": {
        "flag": "🇪🇸",
        "words": [
            ("Hola", "OH-lah", "Hello"),
            ("Gracias", "GRAH-see-ahs", "Thank you"),
            ("Amor", "ah-MOR", "Love"),
            ("Agua", "AH-gwah", "Water"),
            ("Amigo", "ah-MEE-goh", "Friend"),
            ("Escuela", "es-KWEH-lah", "School"),
            ("Comida", "koh-MEE-dah", "Food"),
            ("Feliz", "feh-LEES", "Happy"),
            ("Gato", "GAH-toh", "Cat"),
            ("Libro", "LEE-broh", "Book")
        ],
        "grammar": [
            ("Ser vs Estar",
             "Both mean 'to be'. Ser describes identity; estar describes states or location.",
             "Soy estudiante = I am a student."),

            ("El / La",
             "El is masculine and la is feminine.",
             "El libro = The book."),

            ("Plural nouns",
             "Usually add -s after vowels and -es after consonants.",
             "Libro → Libros.")
        ],
        "story": [
            ("¡Hola!", "Hello!", ["Hola", "Agua", "Libro"]),
            ("Un café, por favor.", "A coffee, please.", ["Café", "Amigo", "Escuela"]),
            ("¡Gracias!", "Thank you!", ["Gracias", "Amor", "Gato"])
        ]
    },

    "French": {
        "flag": "🇫🇷",
        "words": [
            ("Bonjour", "bohn-ZHOOR", "Hello"),
            ("Merci", "mehr-SEE", "Thank you"),
            ("Amour", "ah-MOOR", "Love"),
            ("Eau", "OH", "Water"),
            ("Ami", "ah-MEE", "Friend"),
            ("École", "ay-KOHL", "School"),
            ("Nourriture", "noo-ree-TOOR", "Food"),
            ("Heureux", "uh-RUH", "Happy"),
            ("Chat", "SHAH", "Cat"),
            ("Livre", "LEEVR", "Book")
        ],
        "grammar": [
            ("Être",
             "The verb être means 'to be'.",
             "Je suis étudiant = I am a student."),

            ("Le / La",
             "Le is masculine and la is feminine.",
             "Le livre = The book."),

            ("Un / Une",
             "These are used for 'a/an'.",
             "Un ami = A friend.")
        ],
        "story": [
            ("Bonjour!", "Hello!", ["Bonjour", "Merci", "Eau"]),
            ("Un café, s'il vous plaît.", "A coffee, please.", ["Café", "Ami", "Livre"]),
            ("Merci beaucoup!", "Thank you very much!", ["Merci", "Chat", "Amour"])
        ]
    },

    "Japanese": {
        "flag": "🇯🇵",
        "words": [
            ("こんにちは", "Konnichiwa", "Hello"),
            ("ありがとう", "Arigatou", "Thank you"),
            ("愛", "Ai", "Love"),
            ("水", "Mizu", "Water"),
            ("友達", "Tomodachi", "Friend"),
            ("学校", "Gakkou", "School"),
            ("食べ物", "Tabemono", "Food"),
            ("幸せ", "Shiawase", "Happiness"),
            ("猫", "Neko", "Cat"),
            ("本", "Hon", "Book")
        ],
        "grammar": [
            ("です",
             "です makes a sentence polite.",
             "学生です = I am a student."),

            ("は",
             "は (wa) marks the topic of a sentence.",
             "私は学生です = I am a student."),

            ("を",
             "を (o) marks the direct object.",
             "水を飲みます = I drink water.")
        ],
        "story": [
            ("こんにちは!", "Hello!", ["こんにちは", "水", "本"]),
            ("水をください。", "Water, please.", ["水", "猫", "友達"]),
            ("ありがとう!", "Thank you!", ["ありがとう", "愛", "学校"])
        ]
    },

    "Hindi": {
        "flag": "🇮🇳",
        "words": [
            ("नमस्ते", "Namaste", "Hello"),
            ("धन्यवाद", "Dhanyavaad", "Thank you"),
            ("प्यार", "Pyaar", "Love"),
            ("पानी", "Paani", "Water"),
            ("दोस्त", "Dost", "Friend"),
            ("स्कूल", "School", "School"),
            ("खाना", "Khaana", "Food"),
            ("खुश", "Khush", "Happy"),
            ("बिल्ली", "Billi", "Cat"),
            ("किताब", "Kitaab", "Book")
        ],
        "grammar": [
            ("Gender",
             "Hindi nouns can be masculine or feminine.",
             "लड़का = Boy, लड़की = Girl."),

            ("Pronouns",
             "मैं means I; तुम means you.",
             "मैं छात्र हूँ = I am a student."),

            ("Verb agreement",
             "Verbs change according to gender and number.",
             "वह पढ़ता है = He studies.")
        ],
        "story": [
            ("नमस्ते!", "Hello!", ["नमस्ते", "पानी", "किताब"]),
            ("मुझे पानी चाहिए।", "I want water.", ["पानी", "दोस्त", "खाना"]),
            ("धन्यवाद!", "Thank you!", ["धन्यवाद", "प्यार", "बिल्ली"])
        ]
    },

    "English": {
        "flag": "🇬🇧",
        "words": [
            ("Gratitude", "GRAT-i-tood", "Thankfulness"),
            ("Curious", "KYOOR-ee-us", "Eager to learn"),
            ("Brave", "BRAYV", "Courageous"),
            ("Journey", "JUR-nee", "A trip"),
            ("Serene", "suh-REEN", "Calm and peaceful"),
            ("Vivid", "VIV-id", "Bright and clear"),
            ("Resilient", "ri-ZIL-yunt", "Able to recover"),
            ("Eloquent", "EL-oh-kwent", "Fluent and expressive"),
            ("Diligent", "DIL-i-jent", "Hardworking"),
            ("Wanderlust", "WON-der-lust", "Desire to travel")
        ],
        "grammar": [
            ("Present Simple",
             "Used for habits and facts.",
             "She studies every day."),

            ("Past Simple",
             "Used for completed past actions.",
             "I visited Delhi."),

            ("Present Continuous",
             "Used for actions happening now.",
             "I am learning English.")
        ],
        "story": [
            ("Good morning!", "A greeting.", ["Good morning", "Thank you", "Goodbye"]),
            ("Where is the café?", "Asking for a location.", ["Where", "When", "Why"]),
            ("Thank you so much!", "Expressing gratitude.", ["Thank you", "Goodbye", "Hello"])
        ]
    }
}


class Wordora:

    def __init__(self, root):
        self.root = root
        self.root.title("Wordora | Learn • Practice • Grow")
        self.root.geometry("1280x820")
        self.root.minsize(1000, 700)
        self.root.configure(bg=BG)

        self.language = "Korean"
        self.current_page = "Home"

        self.word_index = 0
        self.grammar_index = 0
        self.flash_revealed = False

        self.quiz_questions = []
        self.quiz_index = 0
        self.quiz_score = 0
        self.quiz_answered = False

        self.story_index = 0
        self.story_score = 0

        self.data = self.load_data()

        self.build_app()
        self.show_page("Home")

    # ---------------- DATA ----------------

    def load_data(self):
        default = {
            "xp": 0,
            "streak": 1,
            "words_learned": 0,
            "lessons": 0,
            "quiz_won": 0,
            "best_score": 0,
            "accuracy": 0,
            "quiz_total": 0,
            "quiz_correct": 0,
            "completed_missions": []
        }

        try:
            if os.path.exists(DATA_FILE):
                with open(DATA_FILE, "r", encoding="utf-8") as file:
                    saved = json.load(file)
                    default.update(saved)
        except Exception:
            pass

        return default

    def save_data(self):
        try:
            with open(DATA_FILE, "w", encoding="utf-8") as file:
                json.dump(self.data, file, indent=4)
        except Exception:
            pass

    def add_xp(self, amount):
        self.data["xp"] += amount
        self.save_data()
        self.update_topbar()

    def update_topbar(self):
        self.xp_label.config(text=f"⭐ {self.data['xp']} XP")

    # ---------------- UI HELPERS ----------------

    def label(self, parent, text, size=11, color=TEXT,
              bold=False, bg=None, **kwargs):

        return tk.Label(
            parent,
            text=text,
            font=("Arial", size, "bold" if bold else "normal"),
            fg=color,
            bg=bg or parent.cget("bg"),
            **kwargs
        )

    def button(self, parent, text, command,
               primary=True, width=None):

        bg = PLUM if primary else LILAC
        fg = WHITE if primary else PLUM

        return tk.Button(
            parent,
            text=text,
            command=command,
            bg=bg,
            fg=fg,
            activebackground=LAVENDER,
            activeforeground=PLUM,
            font=("Arial", 10, "bold"),
            relief="flat",
            bd=0,
            padx=17,
            pady=10,
            cursor="hand2",
            width=width
        )

    def card(self, parent, color=WHITE, padx=18, pady=16):
        frame = tk.Frame(
            parent,
            bg=color,
            padx=padx,
            pady=pady,
            highlightbackground=BORDER,
            highlightthickness=1
        )
        return frame

    def heading(self, parent, title, subtitle=""):
        self.label(
            parent, title, 23, PLUM, True
        ).pack(anchor="w")

        if subtitle:
            self.label(
                parent, subtitle, 10, MUTED
            ).pack(anchor="w", pady=(5, 15))

    # ---------------- MAIN LAYOUT ----------------

    def build_app(self):

        self.sidebar = tk.Frame(
            self.root, bg="#F2E9FF", width=210
        )
        self.sidebar.pack(side="left", fill="y")
        self.sidebar.pack_propagate(False)

        self.label(
            self.sidebar, "✦", 38, "#9470CC", True, "#F2E9FF"
        ).pack(anchor="center", pady=(30, 0))

        self.label(
            self.sidebar, "Wordora", 23, PLUM, True, "#F2E9FF"
        ).pack(anchor="center")

        self.label(
            self.sidebar, "Learn • Practice • Grow",
            9, MUTED, bg="#F2E9FF"
        ).pack(anchor="center", pady=(0, 30))

        self.nav_buttons = {}

        navigation = [
            ("Home", "⌂"),
            ("Vocabulary", "▣"),
            ("Grammar", "▤"),
            ("Flashcards", "▧"),
            ("Quiz", "✧"),
            ("Story Mode", "▸"),
            ("Progress", "↗"),
            ("Achievements", "♛"),
            ("Settings", "⚙")
        ]

        for name, icon in navigation:

            btn = tk.Button(
                self.sidebar,
                text=f"   {icon}    {name}",
                anchor="w",
                bg="#F2E9FF",
                fg=PLUM,
                activebackground=LILAC,
                activeforeground=PLUM,
                font=("Arial", 10, "bold"),
                relief="flat",
                bd=0,
                padx=15,
                pady=12,
                cursor="hand2",
                command=lambda p=name: self.show_page(p)
            )

            btn.pack(fill="x", padx=12, pady=2)
            self.nav_buttons[name] = btn

        self.label(
            self.sidebar,
            "Dream bigger,\nspeak wider ♡",
            14, PLUM, True, "#F2E9FF",
            justify="center"
        ).pack(side="bottom", pady=35)

        self.main = tk.Frame(self.root, bg=BG)
        self.main.pack(side="right", fill="both", expand=True)

        self.topbar = tk.Frame(self.main, bg=BG, height=75)
        self.topbar.pack(fill="x", padx=30, pady=(15, 0))

        self.top_title = self.label(
            self.topbar, "Good morning!", 20, PLUM, True, BG
        )
        self.top_title.pack(side="left")

        self.xp_label = tk.Label(
            self.topbar,
            text=f"⭐ {self.data['xp']} XP",
            bg=LILAC,
            fg=PLUM,
            font=("Arial", 11, "bold"),
            padx=15,
            pady=9
        )
        self.xp_label.pack(side="right", padx=5)

        self.streak_label = tk.Label(
            self.topbar,
            text=f"🔥 {self.data['streak']} Day Streak",
            bg=PINK,
            fg=PLUM,
            font=("Arial", 10, "bold"),
            padx=14,
            pady=9
        )
        self.streak_label.pack(side="right", padx=5)

        self.body_container = tk.Frame(self.main, bg=BG)
        self.body_container.pack(fill="both", expand=True)

        self.canvas = tk.Canvas(
            self.body_container,
            bg=BG,
            highlightthickness=0
        )

        self.scrollbar = tk.Scrollbar(
            self.body_container,
            orient="vertical",
            command=self.canvas.yview
        )

        self.canvas.configure(
            yscrollcommand=self.scrollbar.set
        )

        self.scrollbar.pack(side="right", fill="y")
        self.canvas.pack(side="left", fill="both", expand=True)

        self.content = tk.Frame(self.canvas, bg=BG)

        self.canvas_window = self.canvas.create_window(
            (0, 0), window=self.content, anchor="nw"
        )

        self.content.bind(
            "<Configure>",
            lambda e: self.canvas.configure(
                scrollregion=self.canvas.bbox("all")
            )
        )

        self.canvas.bind(
            "<Configure>",
            lambda e: self.canvas.itemconfigure(
                self.canvas_window, width=e.width
            )
        )

        self.canvas.bind_all(
            "<MouseWheel>",
            lambda e: self.canvas.yview_scroll(
                int(-1 * (e.delta / 120)), "units"
            )
        )

    # ---------------- NAVIGATION ----------------

    def show_page(self, page):

        self.current_page = page

        for name, btn in self.nav_buttons.items():
            btn.config(
                bg=LAVENDER if name == page else "#F2E9FF",
                fg=PLUM
            )

        self.top_title.config(text=page)
        self.update_topbar()

        for widget in self.content.winfo_children():
            widget.destroy()

        self.canvas.yview_moveto(0)

        pages = {
            "Home": self.home_page,
            "Vocabulary": self.vocabulary_page,
            "Grammar": self.grammar_page,
            "Flashcards": self.flashcard_page,
            "Quiz": self.quiz_page,
            "Story Mode": self.story_page,
            "Progress": self.progress_page,
            "Achievements": self.achievement_page,
            "Settings": self.settings_page
        }

        pages[page]()

    # ---------------- DASHBOARD ----------------

    def home_page(self):

        self.label(
            self.content,
            "Good morning, Learner! ♡",
            24, PLUM, True
        ).pack(anchor="w", pady=(5, 3))

        self.label(
            self.content,
            "Let's learn something new today!",
            11, MUTED
        ).pack(anchor="w", pady=(0, 17))

        layout = tk.Frame(self.content, bg=BG)
        layout.pack(fill="x")

        left = tk.Frame(layout, bg=BG)
        left.pack(side="left", fill="both", expand=True, padx=(0, 12))

        right = tk.Frame(layout, bg=BG, width=255)
        right.pack(side="right", fill="y")
        right.pack_propagate(False)

        # Hero card

        hero = self.card(left, LILAC, 25, 25)
        hero.pack(fill="x", pady=(0, 15))

        self.label(
            hero, "✦ YOUR LEARNING JOURNEY",
            9, "#8060B0", True, LILAC
        ).pack(anchor="w")

        self.label(
            hero,
            "Explore the World\nwith Wordora ✨",
            24, PLUM, True, LILAC,
            justify="left"
        ).pack(anchor="w", pady=(12, 8))

        self.label(
            hero,
            "Discover new words, complete missions\nand unlock your next level.",
            10, MUTED, bg=LILAC,
            justify="left"
        ).pack(anchor="w", pady=(0, 15))

        self.button(
            hero, "Continue Learning  →",
            lambda: self.show_page("Vocabulary")
        ).pack(anchor="w")

        # Today's mission

        mission = self.card(right, PINK, 16, 18)
        mission.pack(fill="x", pady=(0, 12))

        self.label(
            mission, "🎯 Today's Mission",
            15, PLUM, True, PINK
        ).pack(anchor="w", pady=(0, 12))

        tasks = [
            ("Learn 5 new words", "words"),
            ("Complete 1 quiz", "quiz"),
            ("Finish a story lesson", "story")
        ]

        for title, key in tasks:

            completed = key in self.data["completed_missions"]

            row = tk.Frame(mission, bg=PINK)
            row.pack(fill="x", pady=5)

            self.label(
                row,
                "✓" if completed else "○",
                13,
                "#8D62C5" if completed else MUTED,
                True,
                PINK
            ).pack(side="left")

            self.label(
                row, title, 9, TEXT, bg=PINK
            ).pack(side="left", padx=7)

        self.button(
            mission, "View Mission →",
            lambda: self.show_page("Progress"),
            False
        ).pack(anchor="w", pady=(12, 0))

        # Stats

        stats = tk.Frame(left, bg=BG)
        stats.pack(fill="x", pady=5)

        stat_data = [
            ("📚", "Words Learned", self.data["words_learned"], PINK),
            ("🎯", "Accuracy", f"{self.data['accuracy']}%", LILAC),
            ("🏆", "Quizzes Won", self.data["quiz_won"], PEACH),
            ("🔥", "Current Streak", f"{self.data['streak']} Days", "#FCE4EA")
        ]

        for icon, title, value, color in stat_data:

            box = self.card(stats, color, 10, 12)
            box.pack(side="left", fill="both", expand=True, padx=3)

            self.label(
                box, icon, 19, PLUM, True, color
            ).pack(anchor="w")

            self.label(
                box, str(value), 16, PLUM, True, color
            ).pack(anchor="w")

            self.label(
                box, title, 8, MUTED, bg=color
            ).pack(anchor="w")

        # Learning paths

        self.label(
            self.content,
            "Choose Your Learning Path ✨",
            19, PLUM, True
        ).pack(anchor="w", pady=(24, 12))

        paths = tk.Frame(self.content, bg=BG)
        paths.pack(fill="x")

        path_data = [
            ("📚", "Vocabulary", "Learn new words", PINK),
            ("📝", "Grammar", "Master the rules", LILAC),
            ("🎴", "Flashcards", "Study smart", PEACH),
            ("🎮", "Quiz", "Test your knowledge", "#F5E0F7"),
            ("📖", "Story Mode", "Learn through stories", "#FCE1E9")
        ]

        for icon, title, desc, color in path_data:

            box = self.card(paths, color, 10, 15)
            box.pack(side="left", fill="both", expand=True, padx=3)

            self.label(
                box, icon, 27, PLUM, True, color
            ).pack(anchor="w")

            self.label(
                box, title, 11, PLUM, True, color
            ).pack(anchor="w", pady=(12, 3))

            self.label(
                box, desc, 8, MUTED, bg=color
            ).pack(anchor="w")

            self.button(
                box, "Explore →",
                lambda p=title: self.show_page(p),
                False
            ).pack(anchor="w", pady=(12, 0))

        # Language selection

        self.label(
            self.content, "Explore Languages",
            19, PLUM, True
        ).pack(anchor="w", pady=(25, 10))

        language_row = tk.Frame(self.content, bg=BG)
        language_row.pack(fill="x", pady=(0, 20))

        for name, info in LANGUAGES.items():

            self.button(
                language_row,
                f"{info['flag']} {name}",
                lambda n=name: self.change_language(n),
                self.language == name
            ).pack(side="left", padx=3, pady=4)

    # ---------------- LANGUAGE ----------------

    def change_language(self, language):
        self.language = language
        self.word_index = 0
        self.grammar_index = 0
        self.flash_revealed = False
        self.quiz_questions = []
        self.story_index = 0
        self.show_page(self.current_page)

    # ---------------- VOCABULARY ----------------

    def vocabulary_page(self):

        words = LANGUAGES[self.language]["words"]
        word, pronunciation, meaning = words[self.word_index]

        self.heading(
            self.content,
            f"{LANGUAGES[self.language]['flag']} {self.language} Vocabulary",
            "Discover useful words and improve your vocabulary."
        )

        self.label(
            self.content,
            f"WORD {self.word_index + 1} / {len(words)}",
            9, MUTED, True
        ).pack(anchor="w", pady=(15, 8))

        box = self.card(self.content, WHITE, 30, 40)
        box.pack(fill="x", pady=8)

        self.label(
            box, word, 35, PLUM, True, WHITE
        ).pack(anchor="center", pady=12)

        self.label(
            box, pronunciation, 13, MUTED, bg=WHITE
        ).pack(anchor="center", pady=5)

        self.label(
            box, meaning, 20, "#B66C91", True, WHITE
        ).pack(anchor="center", pady=12)

        self.label(
            box,
            "Take your time and remember the word.",
            10, MUTED, bg=WHITE
        ).pack(anchor="center", pady=5)

        row = tk.Frame(self.content, bg=BG)
        row.pack(fill="x", pady=20)

        self.button(
            row, "← Previous",
            lambda: self.move_word(-1), False
        ).pack(side="left")

        self.button(
            row, "I learned this word ✓",
            self.learn_word
        ).pack(side="right")

        self.button(
            self.content, "Next Word →",
            lambda: self.move_word(1), False
        ).pack(anchor="center")

    def move_word(self, step):
        words = LANGUAGES[self.language]["words"]
        self.word_index = (self.word_index + step) % len(words)
        self.show_page("Vocabulary")

    def learn_word(self):
        self.data["words_learned"] += 1
        self.add_xp(5)
        self.save_data()
        messagebox.showinfo(
            "Wordora", "Great! You earned 5 XP."
        )
        self.move_word(1)

    # ---------------- GRAMMAR ----------------

    def grammar_page(self):

        rules = LANGUAGES[self.language]["grammar"]
        title, description, example = rules[self.grammar_index]

        self.heading(
            self.content,
            f"{self.language} Grammar",
            "Understand the rules and build better sentences."
        )

        box = self.card(self.content, WHITE, 28, 30)
        box.pack(fill="x", pady=20)

        self.label(
            box,
            f"LESSON {self.grammar_index + 1} / {len(rules)}",
            9, MUTED, True, WHITE
        ).pack(anchor="w")

        self.label(
            box, title, 25, PLUM, True, WHITE
        ).pack(anchor="w", pady=20)

        self.label(
            box, description, 13, MUTED, bg=WHITE,
            wraplength=650, justify="left"
        ).pack(anchor="w", pady=5)

        example_box = tk.Frame(
            box, bg=LILAC, padx=18, pady=18
        )
        example_box.pack(fill="x", pady=20)

        self.label(
            example_box, "EXAMPLE",
            9, MUTED, True, LILAC
        ).pack(anchor="w")

        self.label(
            example_box, example,
            15, PLUM, True, LILAC
        ).pack(anchor="w", pady=8)

        row = tk.Frame(self.content, bg=BG)
        row.pack(fill="x")

        self.button(
            row, "← Previous",
            lambda: self.move_grammar(-1), False
        ).pack(side="left")

        self.button(
            row, "Next Lesson →",
            lambda: self.move_grammar(1)
        ).pack(side="right")

    def move_grammar(self, step):
        rules = LANGUAGES[self.language]["grammar"]
        self.grammar_index = (self.grammar_index + step) % len(rules)
        self.show_page("Grammar")

    # ---------------- FLASHCARDS ----------------

    def flashcard_page(self):

        words = LANGUAGES[self.language]["words"]
        word, pronunciation, meaning = words[self.word_index]

        self.heading(
            self.content,
            "Flashcard Studio 🎴",
            "Remember the word before revealing its meaning."
        )

        self.label(
            self.content,
            f"CARD {self.word_index + 1} / {len(words)}",
            9, MUTED, True
        ).pack(anchor="w", pady=15)

        box = self.card(self.content, LILAC, 30, 55)
        box.pack(fill="x", pady=10)

        self.label(
            box, "✦ WORDORA FLASHCARD ✦",
            10, MUTED, True, LILAC
        ).pack(anchor="center")

        self.label(
            box, word, 38, PLUM, True, LILAC
        ).pack(anchor="center", pady=25)

        if self.flash_revealed:

            self.label(
                box, pronunciation, 13, MUTED, bg=LILAC
            ).pack(anchor="center", pady=5)

            self.label(
                box, meaning, 22, CORAL, True, LILAC
            ).pack(anchor="center", pady=10)

        self.button(
            self.content,
            "Hide Answer" if self.flash_revealed else "Reveal Answer",
            self.toggle_flash
        ).pack(anchor="center", pady=10)

        row = tk.Frame(self.content, bg=BG)
        row.pack(fill="x", pady=15)

        self.button(
            row, "← Previous",
            lambda: self.flash_move(-1), False
        ).pack(side="left")

        self.button(
            row, "Next Card →",
            lambda: self.flash_move(1)
        ).pack(side="right")

    def toggle_flash(self):
        self.flash_revealed = not self.flash_revealed
        self.show_page("Flashcards")

    def flash_move(self, step):
        words = LANGUAGES[self.language]["words"]
        self.word_index = (self.word_index + step) % len(words)
        self.flash_revealed = False
        self.show_page("Flashcards")

    # ---------------- QUIZ ----------------

    def start_quiz(self):

        words = LANGUAGES[self.language]["words"]
        selected = random.sample(words, 5)

        self.quiz_questions = []

        for word, pronunciation, meaning in selected:

            wrong = [
                item[2] for item in words
                if item[2] != meaning
            ]

            options = random.sample(wrong, 3) + [meaning]
            random.shuffle(options)

            self.quiz_questions.append(
                (word, meaning, options)
            )

        self.quiz_index = 0
        self.quiz_score = 0
        self.quiz_answered = False

        self.show_page("Quiz")

    def quiz_page(self):

        self.heading(
            self.content,
            "Quick Quiz ✨",
            "Challenge yourself and earn XP!"
        )

        if not self.quiz_questions:

            box = self.card(self.content, LILAC, 35, 40)
            box.pack(fill="x", pady=20)

            self.label(
                box, "Ready for a challenge?",
                22, PLUM, True, LILAC
            ).pack(anchor="center", pady=15)

            self.label(
                box, "5 questions • Instant feedback • XP rewards",
                11, MUTED, bg=LILAC
            ).pack(anchor="center", pady=10)

            self.button(
                box, "Start Quiz →",
                self.start_quiz
            ).pack(anchor="center", pady=15)

            return

        if self.quiz_index >= len(self.quiz_questions):
            self.quiz_result()
            return

        word, answer, options = self.quiz_questions[self.quiz_index]

        self.label(
            self.content,
            f"QUESTION {self.quiz_index + 1} / 5",
            10, MUTED, True
        ).pack(anchor="w", pady=15)

        box = self.card(self.content, WHITE, 30, 35)
        box.pack(fill="x", pady=10)

        self.label(
            box, word, 35, PLUM, True, WHITE
        ).pack(anchor="center", pady=15)

        self.label(
            box, "Choose the correct meaning.",
            12, MUTED, bg=WHITE
        ).pack(anchor="center")

        self.feedback = self.label(
            self.content, "", 12, PLUM, True
        )
        self.feedback.pack(anchor="center", pady=8)

        self.option_frame = tk.Frame(
            self.content, bg=BG
        )
        self.option_frame.pack(fill="x")

        for option in options:

            self.button(
                self.option_frame,
                option,
                lambda o=option: self.check_answer(o),
                False
            ).pack(fill="x", pady=5)

    def check_answer(self, selected):

        if self.quiz_answered:
            return

        self.quiz_answered = True

        answer = self.quiz_questions[self.quiz_index][1]

        self.data["quiz_total"] += 1

        if selected == answer:

            self.quiz_score += 1
            self.data["quiz_correct"] += 1

            self.feedback.config(
                text="✓ Correct! Excellent work!",
                fg="#A05B88"
            )

        else:

            self.feedback.config(
                text=f"Correct answer: {answer}",
                fg=CORAL
            )

        total = self.data["quiz_total"]
        correct = self.data["quiz_correct"]

        self.data["accuracy"] = round(
            (correct / total) * 100
        )

        self.save_data()

        self.root.after(1100, self.next_question)

    def next_question(self):

        self.quiz_index += 1
        self.quiz_answered = False

        self.show_page("Quiz")

    def quiz_result(self):

        score = self.quiz_score

        box = self.card(self.content, LILAC, 35, 45)
        box.pack(fill="x", pady=20)

        self.label(
            box, "QUIZ COMPLETED! 🎉",
            18, PLUM, True, LILAC
        ).pack(anchor="center")

        self.label(
            box, f"{score}/5",
            42, PLUM, True, LILAC
        ).pack(anchor="center", pady=15)

        self.label(
            box,
            "Amazing effort! Keep learning.",
            12, MUTED, bg=LILAC
        ).pack(anchor="center")

        self.data["lessons"] += 1

        if score >= 3:
            self.data["quiz_won"] += 1

        self.data["best_score"] = max(
            self.data["best_score"], score
        )

        self.data["completed_missions"] = list(
            set(self.data["completed_missions"] + ["quiz"])
        )

        self.add_xp(score * 10)
        self.save_data()

        self.button(
            self.content, "Try Again →",
            self.start_quiz
        ).pack(anchor="center", pady=15)

    # ---------------- STORY MODE ----------------

    def story_page(self):

        stories = LANGUAGES[self.language]["story"]

        self.heading(
            self.content,
            "Story Mode 📖",
            "Learn a language through everyday conversations."
        )

        if self.story_index >= len(stories):

            box = self.card(self.content, PINK, 30, 40)
            box.pack(fill="x", pady=20)

            self.label(
                box, "STORY COMPLETED! ✨",
                22, PLUM, True, PINK
            ).pack(anchor="center", pady=15)

            self.label(
                box, f"You completed {len(stories)} scenes.",
                12, MUTED, bg=PINK
            ).pack(anchor="center")

            self.button(
                box, "Play Again",
                self.restart_story
            ).pack(anchor="center", pady=20)

            self.data["completed_missions"] = list(
                set(self.data["completed_missions"] + ["story"])
            )

            self.add_xp(20)
            self.save_data()
            return

        sentence, meaning, options = stories[self.story_index]

        box = self.card(self.content, LILAC, 30, 40)
        box.pack(fill="x", pady=20)

        self.label(
            box,
            f"SCENE {self.story_index + 1} / {len(stories)}",
            9, MUTED, True, LILAC
        ).pack(anchor="w")

        self.label(
            box, "💬 Conversation Challenge",
            18, PLUM, True, LILAC
        ).pack(anchor="w", pady=15)

        self.label(
            box, sentence,
            25, PLUM, True, LILAC
        ).pack(anchor="center", pady=15)

        self.label(
            box, meaning,
            13, MUTED, bg=LILAC
        ).pack(anchor="center", pady=5)

        self.label(
            box, "Choose the matching word:",
            11, TEXT, True, LILAC
        ).pack(anchor="w", pady=(25, 10))

        for option in options:

            self.button(
                box, option,
                lambda o=option: self.story_answer(o),
                False
            ).pack(fill="x", pady=5)

    def story_answer(self, selected):

        stories = LANGUAGES[self.language]["story"]
        correct = stories[self.story_index][2][0]

        if selected == correct:

            messagebox.showinfo(
                "Wordora", "Correct! You earned 10 XP."
            )
            self.add_xp(10)

        else:

            messagebox.showinfo(
                "Wordora",
                f"Good try! The correct word was {correct}."
            )

        self.story_index += 1
        self.show_page("Story Mode")

    def restart_story(self):
        self.story_index = 0
        self.show_page("Story Mode")

    # ---------------- PROGRESS ----------------

    def progress_page(self):

        self.heading(
            self.content,
            "Your Learning Journey",
            "Every small step brings you closer to fluency."
        )

        stats = [
            ("Total XP", self.data["xp"], LILAC),
            ("Words Learned", self.data["words_learned"], PINK),
            ("Lessons Completed", self.data["lessons"], PEACH),
            ("Quiz Accuracy", f"{self.data['accuracy']}%", "#F3E5F5")
        ]

        for title, value, color in stats:

            box = self.card(self.content, color, 20, 17)
            box.pack(fill="x", pady=6)

            self.label(
                box, title, 11, MUTED, bg=color
            ).pack(side="left")

            self.label(
                box, str(value), 17, PLUM, True, color
            ).pack(side="right")

        self.label(
            self.content, "YOUR NEXT MILESTONE",
            11, MUTED, True
        ).pack(anchor="w", pady=(25, 10))

        xp = self.data["xp"]
        target = 100

        box = self.card(self.content, LILAC, 20, 20)
        box.pack(fill="x")

        self.label(
            box, "First 100 XP ⭐",
            16, PLUM, True, LILAC
        ).pack(anchor="w")

        self.label(
            box,
            "Milestone reached!" if xp >= target
            else f"{target - xp} XP remaining",
            10, MUTED, bg=LILAC
        ).pack(anchor="w", pady=7)

        bar = tk.Canvas(
            box, height=14, bg="#DFD3F0",
            highlightthickness=0
        )
        bar.pack(fill="x", pady=10)

        bar.update_idletasks()
        width = max(bar.winfo_width(), 100)

        bar.create_rectangle(
            0, 0,
            width * min(xp / target, 1),
            14,
            fill="#B78DE0",
            outline=""
        )

    # ---------------- ACHIEVEMENTS ----------------

    def achievement_page(self):

        self.heading(
            self.content,
            "Your Achievements 🏆",
            "Celebrate every milestone."
        )

        achievements = [
            ("⭐", "First Steps", "Earn your first XP", self.data["xp"] >= 5),
            ("📚", "Word Collector", "Learn 5 words", self.data["words_learned"] >= 5),
            ("🎯", "Quiz Explorer", "Complete a quiz", self.data["quiz_total"] >= 1),
            ("🔥", "Consistency", "Build your learning streak", self.data["streak"] >= 3),
            ("👑", "XP Champion", "Earn 100 XP", self.data["xp"] >= 100),
            ("📖", "Story Lover", "Complete story mode", "story" in self.data["completed_missions"])
        ]

        for icon, title, description, unlocked in achievements:

            color = PEACH if unlocked else "#F1ECF3"

            box = self.card(self.content, color, 20, 18)
            box.pack(fill="x", pady=6)

            self.label(
                box, icon, 26, PLUM, True, color
            ).pack(side="left", padx=(0, 15))

            details = tk.Frame(box, bg=color)
            details.pack(side="left", fill="x", expand=True)

            self.label(
                details, title, 13, PLUM, True, color
            ).pack(anchor="w")

            self.label(
                details, description, 9, MUTED, bg=color
            ).pack(anchor="w", pady=4)

            self.label(
                box,
                "UNLOCKED ✓" if unlocked else "LOCKED",
                9,
                "#A06AAE" if unlocked else MUTED,
                True,
                color
            ).pack(side="right")

    # ---------------- SETTINGS ----------------

    def settings_page(self):

        self.heading(
            self.content,
            "Settings ⚙",
            "Personalise your learning experience."
        )

        box = self.card(self.content, WHITE, 22, 25)
        box.pack(fill="x", pady=10)

        self.label(
            box, "Choose your learning language",
            14, PLUM, True, WHITE
        ).pack(anchor="w", pady=(0, 10))

        self.language_var = tk.StringVar(value=self.language)

        menu = tk.OptionMenu(
            box,
            self.language_var,
            *LANGUAGES.keys(),
            command=self.change_language
        )

        menu.config(
            bg=LILAC,
            fg=PLUM,
            relief="flat",
            font=("Arial", 11),
            highlightthickness=0
        )

        menu.pack(anchor="w")

        box2 = self.card(self.content, PINK, 22, 25)
        box2.pack(fill="x", pady=10)

        self.label(
            box2, "About Wordora",
            15, PLUM, True, PINK
        ).pack(anchor="w")

        self.label(
            box2,
            "Wordora is your personal language-learning studio.\n"
            "Learn new words, practise grammar and explore stories.",
            11, MUTED, bg=PINK,
            justify="left"
        ).pack(anchor="w", pady=10)

        self.label(
            box2, "Learn • Practice • Grow ♡",
            11, PLUM, True, PINK
        ).pack(anchor="w")

        self.button(
            self.content, "Save Progress",
            self.save_data
        ).pack(anchor="w", pady=15)


# ==================================================
# RUN APP
# ==================================================

if __name__ == "__main__":

    root = tk.Tk()
    app = Wordora(root)
    root.mainloop()