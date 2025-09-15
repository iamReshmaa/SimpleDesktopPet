import tkinter as tk
import random
import winsound
import pygame
import os

pygame.init()

# WINDOWS AND CANVAS
# Create Bob's home (the window)
window = tk.Tk()
window.overrideredirect(True)
W = window.winfo_screenwidth()   # Full screen width!
H = window.winfo_screenheight()  # Full screen height!
window.title("Bob's Desktop")
window.geometry(f"{W}x{H}+0+0")
window.configure(bg='red')
window.attributes('-transparentcolor', 'red')
window.attributes('-topmost', True)

# Create Bob's world - its like a furniture in the home (the canvas where he'll live)
canvas = tk.Canvas(window, width=W, height=H, bg='red', highlightthickness=0)
canvas.pack()

# CREATE BOB! (a simple circle for now)
# Bob's body
bob = canvas.create_oval(200, 100, 250, 140, fill='pink', outline='black')
# Put ALL other parts near the same area:
left_eye = canvas.create_oval(210, 115, 215, 120, fill='black')
right_eye = canvas.create_oval(235, 115, 240, 120, fill='black')
left_ear = canvas.create_polygon(205, 100, 200, 80, 215, 95, fill='pink', outline='black')
right_ear = canvas.create_polygon(245, 100, 250, 80, 235, 95, fill='pink', outline='black')
left_blush = canvas.create_oval(205, 123, 218, 128, fill='#F08080', outline='')
right_blush = canvas.create_oval(232, 123, 245, 128, fill='#F08080', outline='')
# Assign all parts the same group tag
canvas.addtag_withtag("bob_parts", bob)
canvas.addtag_withtag("bob_parts", left_eye)
canvas.addtag_withtag("bob_parts", right_eye)
canvas.addtag_withtag("bob_parts", left_ear)
canvas.addtag_withtag("bob_parts", right_ear)
canvas.addtag_withtag("bob_parts", left_blush)
canvas.addtag_withtag("bob_parts", right_blush)
# EXIT KEY as a smal x in circle left top
# Draw a circle on the canvas (acts like button)
exit_button = canvas.create_oval(7, 7, 27, 27, fill="red", outline="white")
# Add "X" text inside the circle
exit_text = canvas.create_text(17, 17, text="X", fill="white", font=("Arial", 12, "bold"))
# Make both circle + text clickable
def on_exit(event=None):
    pygame.quit()
    window.destroy()

canvas.tag_bind(exit_button, "<Button-1>", on_exit)
canvas.tag_bind(exit_text, "<Button-1>", on_exit)

# SOUND AND JUMP
jumping = False
def reset_jumping():
    global jumping
    jumping = False
def bob_clicked(event):
    global jumping
    
    jumping = True
    meows = ["meow1.wav","meow2.wav","meow3.wav","meow4.wav"]
    chosen_meow = random.choice(meows)
    try:
        sound = pygame.mixer.Sound(chosen_meow)
        sound.set_volume(0.1)
        sound.play()
    except:
        # Fallback if sound files don't exist
        winsound.Beep(500, 200)

    
 
    # Change Bob's color when clicked when clicked
    colors = ['lightblue']
    new_color = random.choice(colors)
    canvas.itemconfig(bob, fill=new_color)
    canvas.itemconfig(left_ear, fill=new_color)
    canvas.itemconfig(right_ear, fill=new_color)
    canvas.after(500, lambda: canvas.itemconfig(bob, fill='pink'))
    canvas.after(500, lambda: canvas.itemconfig(left_ear, fill='pink'))
    canvas.after(500, lambda: canvas.itemconfig(right_ear, fill='pink'))
    # jump
    canvas.move("bob_parts", 0, -50)  # Jump up 30 pixels
    canvas.after(300, lambda: canvas.move("bob_parts", 0, 50))
    canvas.after(300, reset_jumping)
    # Put text right above Bob
    x1, y1, x2, y2 = canvas.coords(bob)
    bob_center_x = (x1 + x2) // 2
    meow_texts = ["Meow!","Purr~","Mew!!","Nya~"]
    text_content = random.choice(meow_texts)
    text = canvas.create_text(bob_center_x, y1-20, text=text_content, fill='white', font=('Comic Sans MS', 24))
    canvas.after(1500, lambda: canvas.delete(text))
canvas.tag_bind("bob_parts", '<Button-1>', bob_clicked)

# Bob behavior
walk_timer = None
current_behavior = "sitting"

def sitting():
    global walk_timer, current_behavior
    # Cancel any ongoing walking
    if walk_timer:
        canvas.after_cancel(walk_timer)
        walk_timer = None
    current_behavior = "sitting"
    # Move Bob to bottom of screen (sitting position)
    x1, y1, x2, y2 = canvas.coords(bob)
    ground_level = H-50  # H- 50 is 50 pixels from bottom
    canvas.move("bob_parts", 0, ground_level - y2)
    # After 3 seconds of sitting, start walking
    canvas.after(3000, walking)

def walking():
    global current_behavior
    current_behavior = "walking"
    # Choose random direction: -1 for left, 1 for right
    direction = random.choice([-1, 1])
    # Start the walking animation
    start_walking(direction)
    # After 10 seconds of walking, go back to sitting
    canvas.after(10000, sitting)

def start_walking(direction):
    global walk_timer, current_behavior
    # Only continue walking if we're still in walking mode
    if current_behavior != "walking":
        return
    # Move Bob
    canvas.move("bob_parts", direction * 3, 0)
    # Check Bob's current position
    x1, y1, x2, y2 = canvas.coords(bob)
    # Bounce off edges by reversing direction
    if x1 <= 0 or x2 >= W:
        direction = direction * -1
    # Continue walking with the same (possibly reversed) direction
    walk_timer = canvas.after(100, start_walking, direction)

# Start Bob's behavior cycle
sitting()
window.mainloop()