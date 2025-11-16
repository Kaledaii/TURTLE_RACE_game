import time
import turtle
import random
COLORS = ['red', 'blue', 'green', 'yellow', 'purple', 'orange', 'pink', 'brown', 'violet', 'black']

HEIGHT, WIDTH = 500, 500
def setup_screen():
    screen=turtle.Screen()
    screen.setup(WIDTH, HEIGHT)
    screen.title("Turtle Racing Game")


def draw_finish_line():
    line = turtle.Turtle()
    line.hideturtle()
    line.pensize(2)
    line.color("gray")
    line.penup()
    line.goto(-WIDTH // 2, HEIGHT // 2 - 20)  # Start at far left
    line.pendown()

    dash_length = 10
    gap_length = 5
    total_length = 0

    while total_length < WIDTH:
        line.forward(dash_length)
        line.penup()
        line.forward(gap_length)
        line.pendown()
        total_length += dash_length + gap_length


def get_num_racers():
    while True:
        num=int(input("Enter number of racers (2-10): "))
        if 2 <= num <= 10:
            return num
        else:
            print("Invalid input. Please enter a number between 2 and 10.")
            continue
racers=get_num_racers()
print(racers)
setup_screen()
draw_finish_line()

random.shuffle(COLORS)
colors=COLORS[:racers]
print(colors)
def create_turtles(colors):
    turtles = []    
    for i,color in enumerate(colors):
         spacex= WIDTH // (len(colors) + 1)
         racer=turtle.Turtle(shape='turtle')
         racer.color(color)
         racer.left(90)
         racer.penup()
         racer.setpos(spacex * (i + 1) - WIDTH // 2, -HEIGHT // 2 + 20)
         racer.pendown()
         turtles.append(racer)
    return turtles


def race(turtles):
    turtles=create_turtles(colors)
    while True:
        for racer in turtles:
            distance=random.randint(1,10)
            racer.forward(distance)
            x,y=racer.pos()
            if y >= HEIGHT // 2 - 20:
                print(f"\n\033[1mThe winner is the {racer.color()[0]} turtle!🎉🎉\033[0m")
                return

race(colors)
time.sleep(5)  # Pause to view the setup screen before closing

#REPLAY
while True:
    ans=input("Do you wanna play again?(Y/N)?: " )
    if ans.lower()=='y':
        turtle.clearscreen()
        racers=get_num_racers()
        print(racers)
        setup_screen()
        draw_finish_line()
        random.shuffle(COLORS)
        colors=COLORS[:racers]
        print(colors)
        race(colors)
        time.sleep(5)
    else:
        print("\033[1mThank you for playing! Goodbye!\033[0m")
        break