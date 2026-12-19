import tkinter as tk
import random

# creating window
root = tk.Tk()
root.title('Space Game')
root.geometry('600x700')
root.configure(bg='#080B1A')
root.resizable(False, False)
score = 0
lives = 3
game_running = True
# canvas
canvas = tk.Canvas(
    root,
    width=600,
    height=700,
    bg="#080B1A",
    highlightthickness=0
)

canvas.pack()
meteor_timer = None
# ========================
# STARTS
# ========================
colors = ["#FFFFFF", "#64748B", "#94A3B8", "#38BDF8"]
stars = []
for i in range(150):
    x = random.randint(0, 600)
    y = random.randint(0, 700)
    size = random.randint(1, 3)
    color = random.choice(colors)
    star = canvas.create_oval(x, y, x + size, y + size, fill=color, outline="")
    stars.append(star)


# score, lives
score_text = canvas.create_text(
    25, 30,
    text="SCORE  0000",
    fill="#00E5FF",
    font=("Consolas", 18, "bold"),
    anchor="w"
)

lives_text = canvas.create_text(
    575, 30,
    text="♥ " * lives,
    fill="#FF477E",
    font=("Arial", 22),
    anchor="e"
)

def update_info():
    canvas.itemconfig(
        score_text,
        text=f"SCORE  {score:04d}"
    )

    canvas.itemconfig(
        lives_text,
        text="♥ " * lives
    )

# spacecraft
canvas.create_polygon(
    300, 580,
    270, 650,
    300, 635,
    330, 650,
    fill="#E2E8F0",
    outline="#00E5FF",
    width=2,
    tags="player"
)

canvas.create_polygon(
    285, 615,
    255, 655,
    290, 640,
    fill="#2563EB",
    outline="#38BDF8",
    tags="player"
)

canvas.create_polygon(
    315, 615,
    345, 655,
    310, 640,
    fill="#2563EB",
    outline="#38BDF8",
    tags="player"
)

canvas.create_oval(
    293, 602,
    307, 624,
    fill="#00E5FF",
    outline="#0284C7",
    width=2,
    tags="player"
)

canvas.create_polygon(
    290, 640,
    300, 675,
    310, 640,
    fill="#FF6B00",
    tags="player"
)

canvas.create_polygon(
    295, 640,
    300, 662,
    305, 640,
    fill="#FFDF00",
    tags="player"
)

# ============================
# keyboard (MOVE)
# ============================
def move_left(event):
    if not game_running:
        return
    x1, y1, x2, y2 = canvas.bbox("player")

    if x1 >= 15:
        canvas.move("player", -15, 0)

def move_right(event):
    if not game_running:
        return
    x1, y1, x2, y2 = canvas.bbox("player")

    if x2 <= 585:
        canvas.move("player", 15, 0)

def move_stars():
    for star in stars:
        canvas.move(star, 0, 2)
        x1, y1, x2, y2 = canvas.coords(star)
        if y1 > 700:
            canvas.move(star, 0, -705)
    root.after(20, move_stars)


# =================================
# meteor
# =================================
meteors = []

def create_meteor():
    global meteor_timer
    if not game_running:
        return
    size = random.randint(25, 55)
    x = random.randint(0, 600 - size)
    meteor = canvas.create_oval(
        x, -size,
        x + size, 0,
        fill="#A0522D",
        outline="#FF8C00",
        width=3
    )
    speed = random.randint(3, 8)
    meteors.append((meteor, speed))
    meteor_timer = root.after(1000, create_meteor)

def move_meteors():
    global score, lives
    if not game_running:
        return
    for meteor, speed in meteors.copy():

        canvas.move(meteor, 0, speed)

        x1, y1, x2, y2 = canvas.coords(meteor)

        if check_collision(meteor):
            lives -= 1

            canvas.delete(meteor)
            meteors.remove((meteor, speed))

            update_info()

            if lives == 0:
                game_over()
                return

        elif y1 > 700:
            score += 10

            canvas.delete(meteor)
            meteors.remove((meteor, speed))

            update_info()

    root.after(20, move_meteors)

# ===================
# collision
# ===================
def check_collision(meteor):
    px1, py1, px2, py2 = canvas.bbox("player")
    mx1, my1, mx2, my2 = canvas.bbox(meteor)

    if px1 < mx2 and px2 > mx1 and py1 < my2 and py2 > my1:
        return True

    return False

def game_over():
    global game_running

    game_running = False

    canvas.create_rectangle(
        70, 220, 530, 480,
        fill="#111827",
        outline="#FF477E",
        width=3,
        tags="end"
    )

    canvas.create_text(
        300, 280,
        text="GAME OVER",
        font=("Arial", 36, "bold"),
        fill="#FF477E",
        tags="end"
    )

    canvas.create_text(
        300, 355,
        text=f"FINAL SCORE: {score}",
        font=("Consolas", 22, "bold"),
        fill="#00E5FF",
        tags="end"
    )

    canvas.create_text(
        300, 425,
        text="Press SPACE to Restart",
        font=("Arial", 16),
        fill="white",
        tags="end"
    )

def restart(event):
    global score, lives, game_running

    if game_running:
        return

    if meteor_timer is not None:
        root.after_cancel(meteor_timer)

    score = 0
    lives = 3
    game_running = True

    canvas.delete("end")

    for meteor, speed in meteors:
        canvas.delete(meteor)

    meteors.clear()

    x1, y1, x2, y2 = canvas.bbox("player")
    center = (x1 + x2) / 2

    canvas.move("player", 300 - center, 0)

    update_info()

    create_meteor()
    move_meteors()


root.bind('<Left>', move_left)
root.bind('<Right>', move_right)
root.bind("<space>", restart)

move_stars()
create_meteor()
move_meteors()


root.mainloop()