
import turtle
import random

# Set up the screen
screen = turtle.Screen()
screen.bgcolor("black")  # black background
screen.title("Interactive Drawing App")
screen.setup(width=800, height=600)

# Create the drawing turtle
drawer = turtle.Turtle()
drawer.speed(0)
drawer.shape("turtle")
drawer.color("white")
drawer.pensize(3)
drawer.pendown()

# Color palette
colors = [
    "#FF6B6B", "#4ECDC4", "#45B7D1", "#96CEB4", "#FFEAA7",
    "#FF69B4", "#FFD700", "#00FF00", "#FF4500", "#8A2BE2",
    "#FF1493", "#00CED1", "#32CD32", "#FF8C00", "#DC143C"
]
current_color_index = 0

# Movement functions
def move_up():
    """Move turtle up"""
    drawer.setheading(90)
    drawer.forward(10)

def move_down():
    """Move turtle down"""
    drawer.setheading(270)
    drawer.forward(10)

def move_left():
    """Move turtle left"""
    drawer.setheading(180)
    drawer.forward(10)

def move_right():
    """Move turtle right"""
    drawer.setheading(0)
    drawer.forward(10)

def change_color():
    """Change to next color in palette"""
    global current_color_index
    current_color_index = (current_color_index + 1) % len(colors)
    drawer.color(colors[current_color_index])
    print(f"Color changed to: {colors[current_color_index]}")

def toggle_pen():
    """Toggle pen up/down"""
    if drawer.isdown():
        drawer.penup()
        print("Pen UP - not drawing")
    else:
        drawer.pendown()
        print("Pen DOWN - drawing")

def clear_drawing():
    """Clear the screen"""
    drawer.clear()
    drawer.penup()
    drawer.home()
    drawer.pendown()
    print("Screen cleared!")

def random_color():
    """Set a random color"""
    color = random.choice(colors)
    drawer.color(color)
    print(f"Random color: {color}")

def increase_size():
    """Increase pen size"""
    current_size = drawer.pensize()
    drawer.pensize(min(current_size + 1, 20))
    print(f"Pen size: {drawer.pensize()}")

def decrease_size():
    """Decrease pen size"""
    current_size = drawer.pensize()
    drawer.pensize(max(current_size - 1, 1))
    print(f"Pen size: {drawer.pensize()}")

# Set up keyboard bindings
screen.listen()
screen.onkey(move_up, "Up")
screen.onkey(move_down, "Down")
screen.onkey(move_left, "Left")
screen.onkey(move_right, "Right")
screen.onkey(change_color, "c")
screen.onkey(toggle_pen, "space")
screen.onkey(clear_drawing, "r")
screen.onkey(random_color, "x")
screen.onkey(increase_size, "+")
screen.onkey(decrease_size, "-")

# Display instructions
instructions = turtle.Turtle()
instructions.hideturtle()
instructions.penup()
instructions.goto(-380, 250)
instructions.color("white")
instructions.write("DRAWING APP CONTROLS:", font=("Arial", 12, "bold"))
instructions.goto(-380, 230)
instructions.write("Arrow Keys: Move turtle", font=("Arial", 10))
instructions.goto(-380, 210)
instructions.write("C: Change color", font=("Arial", 10))
instructions.goto(-380, 190)
instructions.write("Space: Toggle pen up/down", font=("Arial", 10))
instructions.goto(-380, 170)
instructions.write("R: Clear screen", font=("Arial", 10))
instructions.goto(-380, 150)
instructions.write("X: Random color", font=("Arial", 10))
instructions.goto(-380, 130)
instructions.write("+/-: Change pen size", font=("Arial", 10))

print("Interactive Drawing App Started!")
print("Use arrow keys to move, 'c' to change color, space to toggle pen, 'r' to clear, 'x' for random color, +/- for pen size")

# Keep the window open
turtle.done()
