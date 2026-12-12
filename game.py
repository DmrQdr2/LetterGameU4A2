import tkinter as tk
import random
import math
import time

root = tk.Tk()
root.title("Cosmic Particle Typist")
root.attributes("-fullscreen", True)

root.bind("<Escape>", lambda e: root.attributes("-fullscreen", False))

SCREEN_WIDTH = root.winfo_screenwidth()
SCREEN_HEIGHT = root.winfo_screenheight()

canvas = tk.Canvas(
    root,
    width=SCREEN_WIDTH,
    height=SCREEN_HEIGHT,
    bg="#05050c",
    highlightthickness=0
)
canvas.pack()

CENTER_X = SCREEN_WIDTH // 2
CENTER_Y = SCREEN_HEIGHT // 2
WARP_SPEED = 12

NUM_STARS = 60
MAX_ACTIVE_LETTERS = 16
MAX_ACTIVE_PARTICLES = 150
PARTICLES_PER_KEY = 20
LETTER_LIFE = 40
FRAME_DELAY = 33

RAINBOW_OUTLINE = [
    "#ff0000",
    "#ff7f00",
    "#ffff00",
    "#00ff00",
    "#00ffff",
    "#0000ff",
    "#8b00ff",
]

fonts = [
    "Arial",
    "Comic Sans MS",
    "Verdana",
    "Helvetica",
    "Times New Roman",
    "Impact",
    "Georgia",
    "Trebuchet MS",
    "Courier New",
    "Calibri"
]

combo = 0
last_key_time = time.time()

stars = [
    [
        random.randint(-SCREEN_WIDTH, SCREEN_WIDTH),
        random.randint(-SCREEN_HEIGHT, SCREEN_HEIGHT),
        random.randint(1, 1000)
    ]
    for _ in range(NUM_STARS)
]

letters = []
particles = []


def draw_stars():
    for star in stars:
        star[2] -= WARP_SPEED

        if star[2] <= 0:
            star[0] = random.randint(-SCREEN_WIDTH, SCREEN_WIDTH)
            star[1] = random.randint(-SCREEN_HEIGHT, SCREEN_HEIGHT)
            star[2] = 1000

        x = CENTER_X + (star[0] * 300) / star[2]
        y = CENTER_Y + (star[1] * 300) / star[2]

        radius = max(1, int((1000 - star[2]) / 250))

        if 0 <= x < SCREEN_WIDTH and 0 <= y < SCREEN_HEIGHT:
            brightness = min(255, int((1000 - star[2]) / 5))
            colour = f"#{brightness:02x}{brightness:02x}{brightness:02x}"

            canvas.create_oval(
                x - radius,
                y - radius,
                x + radius,
                y + radius,
                fill=colour,
                outline="",
                tags="star"
            )


def key_pressed(event):
    global combo
    global last_key_time

    char = event.char

    if not char.isprintable():
        return

    current_time = time.time()

    if current_time - last_key_time <= 2:
        combo += 1
    else:
        combo = 1

    last_key_time = current_time

    if len(letters) >= MAX_ACTIVE_LETTERS:
        letters.pop(0)

    x = random.randint(150, SCREEN_WIDTH - 150)
    y = random.randint(150, SCREEN_HEIGHT - 150)

    glow_colour = (
        random.randint(120, 255),
        random.randint(120, 255),
        random.randint(120, 255)
    )

    selected_font = random.choice(fonts)

    letters.append({
        "char": char,
        "x": x,
        "y": y,
        "life": LETTER_LIFE,
        "size": 120,
        "glow": glow_colour,
        "font": selected_font
    })

    if len(particles) >= MAX_ACTIVE_PARTICLES:
        particles[:] = particles[-(MAX_ACTIVE_PARTICLES - PARTICLES_PER_KEY):]

    for _ in range(PARTICLES_PER_KEY):
        angle = random.uniform(0, 2 * math.pi)
        speed = random.uniform(2.2, 6.6)

        particle_colour = (
            random.randint(100, 255),
            random.randint(100, 255),
            random.randint(100, 255)
        )

        particles.append({
            "x": x,
            "y": y,
            "vx": math.cos(angle) * speed,
            "vy": math.sin(angle) * speed,
            "life": 24,
            "colour": particle_colour
        })


def get_combo_style(combo_value):
    if combo_value >= 1000:
        return "#000000", RAINBOW_OUTLINE

    if combo_value >= 900:
        return "#ff69b4", None
    if combo_value >= 800:
        return "#ff8c00", None
    if combo_value >= 700:
        return "#ffd700", None
    if combo_value >= 600:
        return "#7fff00", None
    if combo_value >= 500:
        return "#00ff7f", None
    if combo_value >= 400:
        return "#1e90ff", None
    if combo_value >= 300:
        return "#8a2be2", None
    if combo_value >= 200:
        return "#ff1493", None
    if combo_value >= 100:
        return "#ff00ff", None

    return "#00ffff", None


def update():
    global combo

    canvas.delete("star", "particle", "letter", "combo_text")
    draw_stars()

    if time.time() - last_key_time > 2:
        combo = 0

    for particle in particles[:]:
        particle["x"] += particle["vx"] * 2
        particle["y"] += particle["vy"] * 2
        particle["life"] -= 2

        if particle["life"] <= 0:
            particles.remove(particle)
        else:
            r, g, b = particle["colour"]
            colour = f"#{r:02x}{g:02x}{b:02x}"

            canvas.create_oval(
                particle["x"] - 4,
                particle["y"] - 4,
                particle["x"] + 4,
                particle["y"] + 4,
                fill=colour,
                outline="",
                tags="particle"
            )

    for letter in letters[:]:
        letter["life"] -= 1

        shrink = letter["life"] / LETTER_LIFE
        size = max(10, int(letter["size"] * shrink))

        glow_r = letter["glow"][0]
        glow_g = letter["glow"][1]
        glow_b = letter["glow"][2]

        glow_colour = f"#{glow_r:02x}{glow_g:02x}{glow_b:02x}"

        x = letter["x"]
        y = letter["y"]
        font_style = (letter["font"], size, "bold")

        glow_offsets = [
            (-3, -3), (3, 3),
            (-3, 3), (3, -3)
        ]

        for dx, dy in glow_offsets:
            canvas.create_text(
                x + dx,
                y + dy,
                text=letter["char"],
                fill=glow_colour,
                font=font_style,
                tags="letter"
            )

        canvas.create_text(
            x,
            y,
            text=letter["char"],
            fill="black",
            font=font_style,
            tags="letter"
        )

        if letter["life"] <= 0:
            letters.remove(letter)

    if combo > 1:
        combo_fill, combo_outline = get_combo_style(combo)

        canvas.create_text(
            SCREEN_WIDTH // 2,
            80,
            text=f"COMBO x{combo}",
            fill=combo_fill,
            font=("Arial", 40, "bold"),
            tags="combo_text"
        )

        if combo_outline:
            for i, outline_colour in enumerate(combo_outline):
                canvas.create_text(
                    SCREEN_WIDTH // 2 + (i - 3) * 3,
                    80,
                    text=f"COMBO x{combo}",
                    fill=outline_colour,
                    font=("Arial", 40, "bold"),
                    tags="combo_text"
                )

    root.after(FRAME_DELAY, update)


root.bind("<Key>", key_pressed)
update()
root.mainloop()
