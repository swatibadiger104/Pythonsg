import random
import time
import turtle

# Game configuration
DELAY = 0.1
SCREEN_SIZE = 600
BOUNDARY = 290

# Set up the screen
screen = turtle.Screen()
screen.title("Snake Game")
screen.bgcolor("#1e1e1e")
screen.setup(width=SCREEN_SIZE, height=SCREEN_SIZE)
screen.tracer(0)  # Turns off automatic screen updates for smooth animation

# Snake head
head = turtle.Turtle()
head.speed(0)
head.shape("square")
head.color("#4caf50")
head.penup()
head.goto(0, 0)
head.direction = "stop"

# Food
food = turtle.Turtle()
food.speed(0)
food.shape("circle")
food.color("#f44336")
food.penup()
food.goto(0, 100)

segments = []
score = 0
high_score = 0

# Scoreboard
pen = turtle.Turtle()
pen.speed(0)
pen.color("white")
pen.penup()
pen.hideturtle()
pen.goto(0, 260)


def update_score():
    pen.clear()
    pen.write(
        f"Score: {score}  |  High Score: {high_score}",
        align="center",
        font=("Courier", 18, "bold"),
    )


update_score()


# Movement functions (prevents 180-degree turns into itself)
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


def move():
    if head.direction == "up":
        head.sety(head.ycor() + 20)
    elif head.direction == "down":
        head.sety(head.ycor() - 20)
    elif head.direction == "left":
        head.setx(head.xcor() - 20)
    elif head.direction == "right":
        head.setx(head.xcor() + 20)


def reset_game():
    global score, DELAY
    time.sleep(0.8)
    head.goto(0, 0)
    head.direction = "stop"

    # Hide and clear body segments
    for segment in segments:
        segment.goto(1000, 1000)
    segments.clear()

    score = 0
    DELAY = 0.1
    update_score()


# Keyboard bindings (Arrow keys + WASD)
screen.listen()
screen.onkeypress(go_up, "Up")
screen.onkeypress(go_down, "Down")
screen.onkeypress(go_left, "Left")
screen.onkeypress(go_right, "Right")
screen.onkeypress(go_up, "w")
screen.onkeypress(go_down, "s")
screen.onkeypress(go_left, "a")
screen.onkeypress(go_right, "d")

# Main game loop
try:
    while True:
        screen.update()

        # Check wall collision
        if (
            head.xcor() > BOUNDARY
            or head.xcor() < -BOUNDARY
            or head.ycor() > BOUNDARY
            or head.ycor() < -BOUNDARY
        ):
            reset_game()

        # Check food collision
        if head.distance(food) < 20:
            # Move food to a random grid-aligned spot
            x = random.randint(-14, 14) * 20
            y = random.randint(-14, 14) * 20
            food.goto(x, y)

            # Add a new body segment
            new_segment = turtle.Turtle()
            new_segment.speed(0)
            new_segment.shape("square")
            new_segment.color("#81c784")
            new_segment.penup()
            segments.append(new_segment)

            # Speed up slightly and update score
            DELAY = max(0.04, DELAY - 0.002)
            score += 10
            if score > high_score:
                high_score = score
            update_score()

        # Move body segments in reverse order
        for i in range(len(segments) - 1, 0, -1):
            segments[i].goto(segments[i - 1].xcor(), segments[i - 1].ycor())

        # Move first segment to where the head is
        if len(segments) > 0:
            segments[0].goto(head.xcor(), head.ycor())

        move()

        # Check self-collision
        for segment in segments:
            if segment.distance(head) < 20:
                reset_game()
                break

        time.sleep(DELAY)

except turtle.Terminator:
    pass  # Handles window closing cleanly
