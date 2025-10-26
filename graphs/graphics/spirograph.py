import turtle
import colorsys

# Set up the screen
screen = turtle.Screen()
screen.bgcolor("black")
screen.title("Hacktoberfest Spirograph")

# Create a turtle
t = turtle.Turtle()
t.speed(0)
turtle.colormode(255)

# Function to generate colors
def get_colors(n):
    return [colorsys.hsv_to_rgb(i/n, 1, 1) for i in range(n)]

# Draw spirograph
n = 36  # number of circles
radius = 100
colors = get_colors(n)

for i in range(n):
    r, g, b = colors[i]
    t.pencolor(int(r*255), int(g*255), int(b*255))
    t.circle(radius)
    t.right(360/n)

t.hideturtle()
turtle.done()
