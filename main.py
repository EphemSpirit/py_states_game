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

while len(correct_guesses) < 50:
    answer_state = screen.textinput(title=f"{len(correct_guesses)}/50 States",
                                    prompt="What's another state's name?").title()

    if answer_state == "Exit":
        missing_states = [state for state in states if state not in correct_guesses]

        data = {
            "State": missing_states
        }
        df = pandas.DataFrame(data)
        df.to_csv("states_to_learn.csv")
        break

    if answer_state in states and answer_state not in correct_guesses:
        t = turtle.Turtle()
        t.hideturtle()
        t.penup()
        correct_guesses.append(answer_state)
        state_data = data[data.state == answer_state]
        t.goto(state_data.x.item(), state_data.y.item())
        t.write(state_data.state.item())