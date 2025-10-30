import random
import tkinter as tk
from playsound import playsound
import threading

# --- Game Setup ---
SECRET_NUMBER = random.randint(1, 100)
SECRET_NUMBER = 1
TRIES_LEFT = 3
MAX_TRIES = 3
particles = []
shooting_stars = []

# --- Sound System ---
def play_sound(sound):
    """Play sound in background thread"""
    try:
        threading.Thread(target=lambda: playsound(sound), daemon=True).start()
    except:
        pass

# --- Particle System ---
class Particle:
    def __init__(self, canvas, x, y, color, size=None):
        self.canvas = canvas
        self.x = x
        self.y = y
        self.vx = random.uniform(-8, 8)
        self.vy = random.uniform(-15, -8)
        self.gravity = 0.6
        self.color = color
        self.size = size or random.randint(6, 12)
        self.lifetime = 60
        self.id = canvas.create_oval(x, y, x+self.size, y+self.size, 
                                     fill=color, outline="")
    
    def update(self):
        self.x += self.vx
        self.y += self.vy
        self.vy += self.gravity
        self.lifetime -= 1
        
        try:
            self.canvas.coords(self.id, self.x, self.y, 
                             self.x+self.size, self.y+self.size)
        except:
            return False
        
        return self.lifetime > 0

class ShootingStar:
    def __init__(self, canvas, screen_width, screen_height):
        self.canvas = canvas
        self.screen_width = screen_width
        self.screen_height = screen_height
        self.x = random.randint(0, screen_width)
        self.y = random.randint(0, screen_height // 3)
        self.speed = random.uniform(15, 25)
        self.length = random.randint(80, 150)
        self.color = random.choice(["#ffffff", "#00ff41", "#00d4ff", "#ffd32a", "#ff00ff"])
        
        # Create star trail
        self.trail = []
        for i in range(5):
            x2 = self.x - (i * 10)
            y2 = self.y + (i * 5)
            size = 3 - i * 0.5
            if size > 0:
                circle = canvas.create_oval(x2, y2, x2+size, y2+size, 
                                          fill=self.color, outline="")
                self.trail.append(circle)
    
    def update(self):
        self.x += self.speed
        self.y += self.speed * 0.5
        
        for i, circle in enumerate(self.trail):
            x2 = self.x - (i * 15)
            y2 = self.y + (i * 8)
            size = 4 - i * 0.7
            if size > 0:
                try:
                    self.canvas.coords(circle, x2, y2, x2+size, y2+size)
                except:
                    pass
        
        if self.x > self.screen_width + 100 or self.y > self.screen_height + 100:
            return False
        return True
    
    def destroy(self):
        for circle in self.trail:
            try:
                self.canvas.delete(circle)
            except:
                pass

def create_shooting_star():
    """Create a new shooting star"""
    star = ShootingStar(canvas, window.winfo_width(), window.winfo_height())
    shooting_stars.append(star)

def update_shooting_stars():
    """Update all shooting stars"""
    global shooting_stars
    shooting_stars = [star for star in shooting_stars if star.update()]
    
    if random.random() < 0.02:
        create_shooting_star()
    
    window.after(50, update_shooting_stars)

def create_explosion(canvas, x, y, colors, count=50):
    """Create massive particle explosion"""
    for _ in range(count):
        particle = Particle(canvas, x, y, random.choice(colors))
        particles.append(particle)

def update_particles():
    """Update all particles"""
    global particles
    particles = [p for p in particles if p.update()]
    window.after(20, update_particles)

# --- Animation Functions ---
def shake_window(intensity=20, times=5):
    """Enhanced shake effect"""
    x = window.winfo_x()
    y = window.winfo_y()
    for i in range(times):
        offset = intensity if i % 2 == 0 else -intensity
        window.geometry(f"+{x+offset}+{y}")
        window.update()
        window.after(40)
    window.geometry(f"+{x}+{y}")

def flash_background(colors, count=8):
    """Flash background colors"""
    for i in range(count):
        color = colors[i % len(colors)]
        window.after(i * 100, lambda c=color: canvas.config(bg=c))
    window.after(count * 100, lambda: canvas.config(bg="#0a0a0f"))

def victory_animation():
    """EPIC victory animation with fireworks"""
    play_sound("assets/victory.wav")
    
    width = window.winfo_width()
    height = window.winfo_height()
    
    # Create multiple explosions
    explosion_positions = [
        (width//4, height//4), (width//2, height//4), (3*width//4, height//4),
        (width//4, height//2), (width//2, height//2), (3*width//4, height//2),
        (width//4, 3*height//4), (width//2, 3*height//4), (3*width//4, 3*height//4),
        (width//3, height//3), (2*width//3, height//3),
        (width//3, 2*height//3), (2*width//3, 2*height//3),
        (width//2, height//5), (width//2, 4*height//5)
    ]
    
    colors = ["#00ff41", "#39ff14", "#00ffff", "#ffff00", "#ff00ff", "#ff3838"]
    
    for i, (x, y) in enumerate(explosion_positions):
        window.after(i * 150, lambda x=x, y=y: create_explosion(canvas, x, y, colors, 60))
    
    # Extra shooting stars
    for i in range(10):
        window.after(i * 200, create_shooting_star)
    
    # Victory text with glow effect
    victory_frame = tk.Frame(window, bg="#000000", highlightthickness=8, 
                            highlightbackground="#00ff41")
    victory_frame.place(relx=0.5, rely=0.4, anchor=tk.CENTER)
    
    victory_text = tk.Label(victory_frame, 
                           text="🏆 WINNER! 🏆\n\n🍫 GET YOUR CHOCOLATE! 🍫",
                           font=("Arial", int(screen_height * 0.08), "bold"),
                           bg="#000000",
                           fg="#00ff41",
                           padx=80, pady=50)
    victory_text.pack()
    
    # Animate victory text for longer
    def pulse_victory(scale=1.0, count=0):
        if count < 25:  # Increased from 15
            scale = 1.0 + 0.15 * abs(12.5 - count)
            size = int(screen_height * 0.08 * scale)
            victory_text.config(font=("Arial", size, "bold"))
            window.after(120, lambda: pulse_victory(scale, count + 1))
        else:
            window.after(1000, victory_frame.destroy)  # Extra pause before destroy
    
    pulse_victory()
    flash_background(["#00ff41", "#39ff14", "#00ffff", "#000000"])

def defeat_animation():
    """Out of tries animation"""
    play_sound("assets/gameover.wav")
    shake_window(25, 7)
    flash_background(["#8b0000", "#ff0000", "#000000"], 10)
    
    # Game over overlay
    overlay = tk.Frame(window, bg="#000000")
    overlay.place(relx=0.5, rely=0.5, anchor=tk.CENTER)
    
    game_over = tk.Label(overlay,
                        text=f"💔 TRY AGAIN!💔\n IT WAS {SECRET_NUMBER}! \nBetter luck next time!",
                        font=("Arial", int(screen_height * 0.07), "bold"),
                        bg="#000000",
                        fg="#ff0000",
                        padx=60, pady=40)
    game_over.pack()
    
    window.after(3500, overlay.destroy)  # Increased from 2500

# --- Game Logic ---
def check_guess():
    global TRIES_LEFT, SECRET_NUMBER

    guess_text = guess_entry.get()
    
    # Input validation
    if not guess_text.isdigit():
        feedback_label.config(text="⚠️ ENTER A NUMBER!", 
                            fg="#ff3838", font=("Arial", int(screen_height * 0.035), "bold"))
        play_sound("assets/error.wav")
        shake_window(12, 3)
        guess_entry.delete(0, tk.END)
        return

    guess = int(guess_text)
    
    if guess < 1 or guess > 100:
        feedback_label.config(text="⚠️ BETWEEN 1-100 ONLY!", 
                            fg="#ff3838", font=("Arial", int(screen_height * 0.035), "bold"))
        play_sound("assets/error.wav")
        shake_window(12, 3)
        guess_entry.delete(0, tk.END)
        return
    
    TRIES_LEFT -= 1
    difference = abs(guess - SECRET_NUMBER)
    
    # Update hearts
    hearts = "💚" * TRIES_LEFT + "💔" * (MAX_TRIES - TRIES_LEFT)
    tries_label.config(text=f"{hearts}")

    if guess == SECRET_NUMBER:
        # VICTORY! AUTO-RESET AFTER CELEBRATION
        victory_animation()
        
        tries_used = MAX_TRIES - TRIES_LEFT
        
        if tries_used == 1:
            message = "🥇 FIRST TRY!"
        elif tries_used == 2:
            message = "🥈 SECOND TRY!"
        else:
            message = "🥉 THIRD TRY!"
        
        feedback_label.config(text=f"🎯 {message} GET YOUR CHOCOLATE! 🍫", 
                            fg="#00ff41", font=("Arial", int(screen_height * 0.04), "bold"))
        
        # Auto-reset after 6 seconds (increased from 4)
        window.after(6000, reset_game)
        
    elif TRIES_LEFT > 0:
        # Wrong guess
        play_sound("assets/wrong.wav")
        shake_window(15, 4)
        
        # Dynamic feedback
        if difference <= 5:
            feedback_label.config(text="🔥🔥🔥 BURNING HOT! SO CLOSE!", 
                                fg="#ff3838", font=("Arial", int(screen_height * 0.038), "bold"))
            create_explosion(canvas, window.winfo_width()//2, 200, 
                           ["#ff3838", "#ff6b00", "#ffff00"], 40)
        elif difference <= 10:
            feedback_label.config(text="♨️♨️ VERY WARM! ALMOST THERE!", 
                                fg="#ff6b00", font=("Arial", int(screen_height * 0.035), "bold"))
        elif difference <= 20:
            feedback_label.config(text="🌡️ Getting Warmer...", 
                                fg="#ffd32a", font=("Arial", int(screen_height * 0.033), "bold"))
        elif guess < SECRET_NUMBER:
            feedback_label.config(text="⬆️ TOO LOW! GO HIGHER!", 
                                fg="#00d4ff", font=("Arial", int(screen_height * 0.035), "bold"))
        else:
            feedback_label.config(text="⬇️ TOO HIGH! GO LOWER!", 
                                fg="#00d4ff", font=("Arial", int(screen_height * 0.035), "bold"))
        
        # Small explosion
        x = window.winfo_width() // 2
        y = 300
        create_explosion(canvas, x, y, ["#ff6b6b", "#ff8c8c"], 20)
        
    else:
        # OUT OF TRIES - AUTO-RESET AFTER ANIMATION
        defeat_animation()
        
        feedback_label.config(text=f"💔 IT WAS {SECRET_NUMBER}! TRY AGAIN!", 
                            fg="#ff0000", font=("Arial", int(screen_height * 0.04), "bold"))
        
        # Auto-reset after 4.5 seconds (increased from 3)
        window.after(4500, reset_game)
    
    guess_entry.delete(0, tk.END)
    guess_entry.focus()

def reset_game():
    """Auto-reset game for next player"""
    global SECRET_NUMBER, TRIES_LEFT
    SECRET_NUMBER = random.randint(1, 100)
    TRIES_LEFT = MAX_TRIES
    
    tries_label.config(text="💚💚💚")
    feedback_label.config(text="🎯 GUESS THE SECRET NUMBER! 🎯", 
                         fg="#00d4ff", font=("Arial", feedback_size, "bold"))
    guess_entry.delete(0, tk.END)
    guess_entry.focus()
    play_sound("assets/start.wav")

def on_enter_press(event):
    check_guess()

def on_escape_press(event):
    """Exit fullscreen on ESC key"""
    window.destroy()

# --- UI Setup ---
window = tk.Tk()
window.title("⚡ ELITE NUMBER HUNTER ⚡")
window.attributes('-fullscreen', True)
window.config(bg="#0a0a0f", cursor="target")
window.bind("<Escape>", on_escape_press)

# Get screen dimensions AFTER fullscreen
window.update_idletasks()
screen_width = window.winfo_screenwidth()
screen_height = window.winfo_screenheight()

# Calculate responsive font sizes based on screen height
title_size = int(screen_height * 0.07)  # 7% of screen height
subtitle_size = int(screen_height * 0.025)  # 2.5% of screen height
feedback_size = int(screen_height * 0.035)  # 3.5% of screen height
entry_size = int(screen_height * 0.06)  # 6% of screen height
button_size = int(screen_height * 0.032)  # 3.2% of screen height
heart_size = int(screen_height * 0.045)  # 4.5% of screen height
instruction_size = int(screen_height * 0.022)  # 2.2% of screen height

# Background canvas
canvas = tk.Canvas(window, width=screen_width, height=screen_height, 
                   bg="#0a0a0f", highlightthickness=0)
canvas.place(x=0, y=0)

# Add animated background stars
def create_stars():
    colors = ["#ffffff", "#00ff41", "#00d4ff", "#ffd32a"]
    for _ in range(150):
        x = random.randint(0, screen_width)
        y = random.randint(0, screen_height)
        size = random.randint(1, 3)
        color = random.choice(colors)
        canvas.create_oval(x, y, x+size, y+size, fill=color, outline="")

create_stars()

# Main container
main_frame = tk.Frame(window, bg="#0a0a0f")
main_frame.place(relx=0.5, rely=0.5, anchor=tk.CENTER)

# Header
header_frame = tk.Frame(main_frame, bg="#0a0a0f")
header_frame.pack(pady=20)

title_label = tk.Label(header_frame, 
                      text="⚡ GUESS & WIN CHOCOLATE! 🍫", 
                      font=("Arial", title_size, "bold"), 
                      bg="#0a0a0f", 
                      fg="#00ff41")
title_label.pack()

subtitle_label = tk.Label(header_frame,
                         text="🎯 Find the Number in 3 Tries! 🎯",
                         font=("Arial", subtitle_size, "bold"),
                         bg="#0a0a0f",
                         fg="#00d4ff")
subtitle_label.pack(pady=int(screen_height * 0.001))

# Game frame
game_frame = tk.Frame(main_frame, bg="#1a1a2e", relief=tk.SOLID, borderwidth=5,
                     highlightbackground="#00d4ff", highlightthickness=3)
game_frame.pack(pady=int(screen_height * 0.03), padx=int(screen_width * 0.05), 
                ipadx=int(screen_width * 0.05), ipady=int(screen_height * 0.05))

# Feedback
feedback_label = tk.Label(game_frame, 
                         text="🎯 GUESS THE SECRET NUMBER! 🎯", 
                         font=("Arial", feedback_size, "bold"), 
                         bg="#1a1a2e", 
                         fg="#00d4ff",
                         wraplength=int(screen_width * 0.8),
                         height=2)
feedback_label.pack(pady=int(screen_height * 0.03))

# Entry
entry_frame = tk.Frame(game_frame, bg="#1a1a2e")
entry_frame.pack(pady=int(screen_height * 0.025))

guess_entry = tk.Entry(entry_frame, 
                       font=("Arial", entry_size, "bold"), 
                       justify="center",
                       width=6,
                       bg="#2d2d44",
                       fg="#00ff41",
                       insertbackground="#00ff41",
                       relief=tk.SOLID,
                       borderwidth=5)
guess_entry.pack(ipady=int(screen_height * 0.02))
guess_entry.bind("<Return>", on_enter_press)
guess_entry.focus()

# Buttons
button_frame = tk.Frame(game_frame, bg="#1a1a2e")
button_frame.pack(pady=int(screen_height * 0.03))

check_button = tk.Button(button_frame, 
                        text="🚀 GUESS! 🚀", 
                        command=check_guess, 
                        font=("Arial", button_size, "bold"), 
                        bg="#00ff41", 
                        fg="#000000",
                        activebackground="#39ff14",
                        activeforeground="#000000",
                        relief=tk.RAISED,
                        borderwidth=5,
                        cursor="hand2",
                        padx=int(screen_width * 0.04),
                        pady=int(screen_height * 0.025))
check_button.pack()

# Tries (Hearts)
tries_label = tk.Label(game_frame, 
                      text="💚💚💚", 
                      font=("Arial", heart_size), 
                      bg="#1a1a2e")
tries_label.pack(pady=int(screen_height * 0.025))

# Instructions at bottom
instructions = tk.Label(window,
                       text="Type your guess (1-100) and press ENTER  •  Win = Get Chocolate! 🍫  •  Press ESC to Exit",
                       font=("Arial", instruction_size, "bold"),
                       bg="#0a0a0f",
                       fg="#ffd32a")
instructions.place(relx=0.5, rely=0.96, anchor=tk.S)

# Hover effects
def on_guess_enter(e):
    new_size = int(button_size * 1.1)
    check_button.config(font=("Arial", new_size, "bold"), bg="#39ff14")

def on_guess_leave(e):
    check_button.config(font=("Arial", button_size, "bold"), bg="#00ff41")

check_button.bind("<Enter>", on_guess_enter)
check_button.bind("<Leave>", on_guess_leave)

# Animate title
def animate_title(colors, index=0):
    title_label.config(fg=colors[index % len(colors)])
    window.after(400, lambda: animate_title(colors, index + 1))

animate_title(["#00ff41", "#39ff14", "#00ffff", "#00d4ff", "#ffd32a"])

# Start animations
update_particles()
update_shooting_stars()

# Create initial shooting stars
for _ in range(3):
    create_shooting_star()

# Welcome sound
play_sound("assets/start.wav")

window.mainloop()