from naiogram.navigation import NavGraph, Page


primary = NavGraph(
    name="welcome",
    child=[
        Page(
            name="home"
        )
    ]
)

primary = Page(
    name="welcome",
    children=[
        Page(name="just"),
        Page(name="something")
    ]
)
