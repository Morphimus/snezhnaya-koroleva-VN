label splashscreen:
    pause 0.5
    return

label start:
    menu:
        "Test":
            jump testing
        "Start Game":
            jump intro

label testing:
    k "Placeholder text."
    g "Yes, placeholder text!"
    "This is narrator text also."

label intro:
    "Game intro placeholder."

label spring1:
    pass

label summer1:
    pass

label autumn1:
    pass

label winter1:
    pass


label end:
    "THE END"
    return
