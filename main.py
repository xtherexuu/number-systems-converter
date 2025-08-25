import questionary as q
from validate import validate
from converter import convert

number_systems_loop = True
converse_loop = True

print("=============================================================")
print("       Welcome to xtherexuu's number systems converter       ")
print("=============================================================")

number_systems = {
    "[2^] - binary": {"power": 2, "validate": {"0", "1"}},
    "[3^] - ternary": {"power": 3, "validate": {"0", "1", "2"}},
    "[8^] - octal": {"power": 8, "validate": {"0", "1", "2", "3", "4", "5", "6", "7"}},
    "[10^] - decimal": {
        "power": 10,
        "validate": {"0", "1", "2", "3", "4", "5", "6", "7", "8", "9"},
    },
    "[16^] - hexadecimal": {
        "power": 16,
        "validate": {
            "0",
            "1",
            "2",
            "3",
            "4",
            "5",
            "6",
            "7",
            "8",
            "9",
            "A",
            "B",
            "C",
            "D",
            "E",
            "F",
        },
    },
}

number_systems_list = number_systems.keys()

while number_systems_loop:
    start_system = q.select(
        "Select the number system from which you want to convert.",
        choices=number_systems_list,
    ).ask()
    end_system = q.select(
        "Select the number system you want to convert to.",
        choices=[x for x in number_systems_list if x != start_system],
    ).ask()
    converse_loop = True

    while converse_loop:
        number = q.text(
            "Enter your number: ",
            validate=lambda text: validate(
                text, number_systems[start_system]["validate"]
            ),
        ).ask()

        # convert
        converted_number = convert(
            number_systems[start_system]["power"],
            number_systems[end_system]["power"],
            number.upper(),
        )

        # print result
        print("")
        print("=============================================================")
        print(
            "\x1b[1mConversion result: \x1b[0m"
            + ": \x1b[1;37;44m"
            + converted_number
            + "\x1b[0m"
        )
        print("=============================================================")
        print("")

        decision = q.select(
            "What do you want to do next?",
            choices=[
                "Convert another number with current number systems.",
                "Convert another number and change number systems.",
                "Exit.",
            ],
        ).ask()

        if decision == "Convert another number with current number systems.":
            continue
        elif decision == "Convert another number and change number systems.":
            converse_loop = False
        else:
            print(decision)
            exit()
