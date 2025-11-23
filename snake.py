import turtle
import time
import random
import math

# --- Game Configuration ---
delay = 0.1
score = 0
high_score = 0
level = 1
game_paused = False

# --- Screen Setup ---
wn = turtle.Screen()
wn.title("Advanced Snake Game")
wn.bgcolor("#1a1a2e")
wn.setup(width=800, height=700)
wn.tracer(0)  # Turns off screen updates for smoother animation

# --- Snake Head ---
head = turtle.Turtle()
head.speed(0)
head.shape("square")
head.color("#00ff00")
head.penup()
head.goto(0, 0)
head.direction = "stop"
head.shapesize(1, 1)

# --- Snake Food ---
food = turtle.Turtle()
food.speed(0)
food.shape("circle")
food.color("#ff6b6b")
food.penup()
food.goto(0, 100)
food.shapesize(0.8, 0.8)

# --- Power-up (Speed boost) ---
powerup = turtle.Turtle()
powerup.speed(0)
powerup.shape("triangle")
powerup.color("#ffd700")
powerup.penup()
powerup.hideturtle()
powerup_active = False

# --- Poison (negative food) ---
poison = turtle.Turtle()
poison.speed(0)
poison.shape("circle")
poison.color("#8b00ff")
poison.penup()
poison.hideturtle()
poison_active = False

# --- Obstacles ---
obstacles = []

# --- Snake Body (List of segments) ---
segments = []

# --- Scoreboard ---
pen = turtle.Turtle()
pen.speed(0)
pen.shape("square")
pen.color("#00ff00")
pen.penup()
pen.hideturtle()
pen.goto(0, 310)
pen.write("Score: 0  High Score: 0  Level: 1", align="center", font=("Arial", 20, "bold"))

# --- Status Bar ---
status_pen = turtle.Turtle()
status_pen.speed(0)
status_pen.color("#00ffff")
status_pen.penup()
status_pen.hideturtle()
status_pen.goto(-380, 310)
status_pen.write("Speed: 0.1", font=("Arial", 14, "normal"))

# --- Draw Border ---
border = turtle.Turtle()
border.speed(0)
border.color("#00ff00")
border.penup()
border.goto(-300, 280)
border.pendown()
border.width(3)
for _ in range(4):
    border.forward(600)
    border.right(90)
border.hideturtle()

# --- Functions ---

def create_obstacle(x, y):
    """Create an obstacle on the game board"""
    obs = turtle.Turtle()
    obs.speed(0)
    obs.shape("square")
    obs.color("#ff4444")
    obs.penup()
    obs.goto(x, y)
    obs.shapesize(1.5, 1.5)
    obstacles.append(obs)

def spawn_obstacles():
    """Spawn initial obstacles"""
    positions = [(-100, -100), (100, 100), (-150, 150), (150, -150)]
    for x, y in positions:
        create_obstacle(x, y)

def spawn_powerup():
    """Spawn a power-up"""
    global powerup_active
    if not powerup_active and random.random() < 0.3:
        x = random.randint(-250, 250)
        y = random.randint(-250, 250)
        powerup.goto(x, y)
        powerup.showturtle()
        powerup_active = True

def spawn_poison():
    """Spawn poison"""
    global poison_active
    if not poison_active and random.random() < 0.15:
        x = random.randint(-250, 250)
        y = random.randint(-250, 250)
        poison.goto(x, y)
        poison.showturtle()
        poison_active = True

def go_up():
    if head.direction != "down":
        head.direction = "up"

def go_down():
    if head.direction != "up":
        head.direction = "down"

def go_left():
    if head.direction != "right":
        head.direction = "left"

def go_right():
    if head.direction != "left":
        head.direction = "right"

def toggle_pause():
    global game_paused
    game_paused = not game_paused

def move():
    if head.direction == "up":
        y = head.ycor()
        head.sety(y + 20)

    if head.direction == "down":
        y = head.ycor()
        head.sety(y - 20)

    if head.direction == "left":
        x = head.xcor()
        head.setx(x - 20)

    if head.direction == "right":
        x = head.xcor()
        head.setx(x + 20)

# --- Initialize Game ---
spawn_obstacles()

# --- Keyboard Bindings ---
wn.listen()
wn.onkeypress(go_up, "w")
wn.onkeypress(go_down, "s")
wn.onkeypress(go_left, "a")
wn.onkeypress(go_right, "d")
# Also support Arrow Keys
wn.onkeypress(go_up, "Up")
wn.onkeypress(go_down, "Down")
wn.onkeypress(go_left, "Left")
wn.onkeypress(go_right, "Right")
# Pause
wn.onkeypress(toggle_pause, "space")

# --- Main Game Loop ---
game_over = False

while not game_over:
    wn.update()
    
    if not game_paused:
        spawn_powerup()
        spawn_poison()

        # 1. Check for collision with border
        if head.xcor() > 300 or head.xcor() < -300 or head.ycor() > 280 or head.ycor() < -280:
            game_over = True

        # 2. Check for collision with obstacles
        for obstacle in obstacles:
            if head.distance(obstacle) < 25:
                game_over = True

        # 3. Check for collision with poison
        if poison_active and head.distance(poison) < 20:
            score = max(0, score - 25)
            poison.hideturtle()
            poison_active = False
            # Remove last segment if exists
            if len(segments) > 0:
                segments[-1].goto(1000, 1000)
                segments.pop()

        # 4. Check for collision with power-up
        if powerup_active and head.distance(powerup) < 20:
            score += 50
            delay = max(0.05, delay - 0.02)
            powerup.hideturtle()
            powerup_active = False
            # Add 2 segments
            for _ in range(2):
                new_segment = turtle.Turtle()
                new_segment.speed(0)
                new_segment.shape("square")
                new_segment.color("#00aa00")
                new_segment.penup()
                segments.append(new_segment)

        # 5. Check for collision with food
        if head.distance(food) < 20:
            # Move food to random spot
            while True:
                x = random.randint(-280, 280)
                y = random.randint(-280, 280)
                # Make sure food doesn't spawn on obstacles
                collision = False
                for obstacle in obstacles:
                    if abs(x - obstacle.xcor()) < 40 or abs(y - obstacle.ycor()) < 40:
                        collision = True
                if not collision:
                    break
            
            food.goto(x, y)

            # Add a segment
            new_segment = turtle.Turtle()
            new_segment.speed(0)
            new_segment.shape("square")
            new_segment.color("#00cc00")
            new_segment.penup()
            segments.append(new_segment)

            # Increase difficulty
            delay -= 0.001

            # Increase the score
            score += 10
            
            # Update level
            level = (score // 100) + 1
            
            if score > high_score:
                high_score = score

        # 6. Move the end segments first in reverse order
        for index in range(len(segments) - 1, 0, -1):
            x = segments[index - 1].xcor()
            y = segments[index - 1].ycor()
            segments[index].goto(x, y)

        # Move segment 0 to where the head is
        if len(segments) > 0:
            x = head.xcor()
            y = head.ycor()
            segments[0].goto(x, y)

        move()

        # 7. Check for collision with body
        for segment in segments:
            if segment.distance(head) < 20:
                game_over = True

        # 8. Update display
        pen.clear()
        pen.goto(0, 310)
        pen.write("Score: {}  High Score: {}  Level: {}".format(score, high_score, level), 
                 align="center", font=("Arial", 20, "bold"))
        
        status_pen.clear()
        status_pen.goto(-380, 310)
        status_pen.write("Speed: {:.2f}".format(1/delay if delay > 0 else 0), font=("Arial", 14, "normal"))

    time.sleep(delay if not game_paused else 0.1)

# Game Over Screen
pen.clear()
pen.color("#ff0000")
pen.goto(0, 310)
pen.write("GAME OVER!", align="center", font=("Arial", 28, "bold"))
pen.goto(0, 260)
pen.color("#ffff00")
pen.write("Final Score: {}  High Score: {}".format(score, high_score), 
         align="center", font=("Arial", 18, "normal"))
pen.goto(0, 200)
pen.color("#00ffff")
pen.write("Close window to exit", align="center", font=("Arial", 14, "normal"))

wn.mainloop()