import matplotlib.pyplot as plt



def draw_data(circle_1, circle_2):
    r1 = circle_1["r"]
    r2 = circle_2["r"]
    x1 = circle_1["x"]
    x2 = circle_2["x"]
    y1 = circle_1["y"]
    y2 = circle_2["y"]

    fig, ax = plt.subplots()  # připravení okna pro vykreslení

    circle_draw_1 = plt.Circle((x1, y1), r1, fill=False, color="blue")  # vytvoření kružnice
    ax.add_patch(circle_draw_1)  # přidání kružnice do okna

    circle_draw_2 = plt.Circle((x2, y2), r2, fill=False, color="green")  # vytvoření kružnice
    ax.add_patch(circle_draw_2)  # přidání kružnice do okna

    rozsah = max(r1, r2, x1, x2, y2, y1)

    ax.set_xlim(-rozsah * 2, rozsah * 2) # nastavení rozsahu os, aby bylo vidět celý graf
    ax.set_ylim(-rozsah * 2, rozsah * 2)

    ax.set_aspect("equal")  # nastavení stejného poměru os, aby kružnice vypadala jako kruh
    plt.show()  # zobrazení okna s kružnicí


circle_1 = {"x": 0, "y": 0, "r": 1}
circle_2 = {"x": 2, "y": 0, "r": 1}
draw_data(circle_1, circle_2)