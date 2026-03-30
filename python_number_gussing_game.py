import random            # random number generate karne kalie
import time              # time calculate karne ke liye
import tkinter as tk  # GUI create karne kalie
from tkinter import messagebox

# sound ke liye windows
try:
    import winsound
    def play_sound(freq, duration):
        winsound.Beep(freq, duration)  # beep sound generate karta hai
except:
    def play_sound(freq, duration):
        pass # ager support na ho to kuch nhi karega

# High Scroe Function

def load_high_score():
    try:
        with open("highscore.txt", "r") as file:
            return int(file.read())  # file se score read
    except:
        return 0 # ager file nahi ho

def save_high_score(score):
    with open("highscore.txt", "w") as file:
        file.write(str(score))  # score save karna

# Difficulty Function
def get_difficulty(level):
    if level == "easy":
        return 1, 50, 15  # start, end, time
    elif level == "medium":
        return 1, 100, 10
    else:
        return 1, 200, 7
    

# Score Function
def calculate_score(attempts, time_taken):
    return max(100 - (attempts * 5 + int(time_taken)), 0)

# GUI (Graphics User Interface) Class
class GuessGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Ultimate Guess Game")

        # difficulty default
        self.start, self.end, self.time_limit = 1, 100, 10

        # random number generate
        self.secret = random.randint(self.start, self.end)

        # attempts count
        self.attempts = 0

        # start time save
        self.start_time = time.time()

        # ================== UI =========================

        # title label
        self.title = tk.Label(root, text = "Guess The Number", font=("Arial", 18))
        self.title.pack(pady=10)

        # entry box
        self.entry = tk.Entry(root)
        self.entry.pack(pady=10)

        # button
        self.button = tk.Button(root, text="Guess", command=self.check_guess)
        self.button.pack(pady=10)

        # result label
        self.result = tk.Label(root, text="")
        self.result.pack(pady=10)

        # animation start
        self.animate()
        
    # Animation
    def animate(self):
        # current color check
        color = self.title.cget("fg")

        # toggle color
        new_color = "blue" if color == "black" else "black"
        self.title.config(fg=new_color)

        # repeat animation
        self.root.after(500, self.animate)

    
    # Check Guess
    def check_guess(self):
        try:
            guess = int(self.entry.get())  # input lena
            self.attempts += 1

            play_sound(500, 100) # click sound

            # time check
            current_time = time.time()
            if current_time - self.start_time > self.time_limit:
                messagebox.showinfo("Time up", "Tu Haar gaya bossry wale hahah!")
                self.root.destory()
                return
            
            # conditions
            if guess > self.secret:
                self.result.config(text="Too Low")
                play_sound(300, 200)
            
            elif guess > self.secret:
                self.result.config(text="Too High")
                play_sound(300, 200)

            else:
                play_sound(1000, 500) # win good

                time_taken = current_time - self.start_time
                score = calculate_score(self.attempts, time_taken)

                high = load_high_score()

                if score > high:
                    save_high_score(score)
                    msg = f"New High Score: {score}"
                else:
                    msg = f"Score: {score}"

                messagebox.showinfo("You Win", msg)
                self.root.destory()
        
        except:
            self.result.config(text="Invalid Input")
            play_sound(200, 300)

# Main  Program
print("Game Start ho raha hai....")


# tkinter window create
root = tk.Tk()

# game object create
game = GuessGame(root)

# loop run
root.mainloop()




























