import turtle
import pandas

screen = turtle.Screen()
screen.title("US States Game")
image = "blank_states_img.gif"
screen.addshape(image)

turtle.shape(image)
turtle.penup()

data = pandas.read_csv("50_states.csv")
states = data.state.to_list()

correct_guesses: list[str] = []

game_is_on = True

while game_is_on:
    answer_state = screen.textinput(title=f"{len(correct_guesses)}/50 States",
                                    prompt="What's another state's name?").title()

    if answer_state in states and answer_state not in correct_guesses:
        t = turtle.Turtle()
        t.hideturtle()
        t.penup()
        correct_guesses.append(answer_state)
        state_data = data[data.state == answer_state]
        t.goto(state_data.x.item(), state_data.y.item())
        t.write(state_data.state.item())

    # all 50 states guessed
    if len(correct_guesses) == 50:
        game_is_on = False


turtle.mainloop()