import tkinter as tk
import random

WIDTH = 600
HEIGHT = 600
MARGIN = 70
BACKGROUND = "#0b0b1a"

# Each palette is a list of colors. Every layer of dots gets one color.
PALETTES = [
    ["#ff4d6d", "#ff8fa3", "#ffb3c1", "#c9184a", "#ff758f"],   # rose
    ["#00f5d4", "#00bbf9", "#9b5de5", "#f15bb5", "#fee440"],   # neon
    ["#ffd166", "#ef476f", "#06d6a0", "#118ab2", "#f78c6b"],   # candy
    ["#a8dadc", "#74c0fc", "#4dabf7", "#339af0", "#1c7ed6"],   # ocean
    ["#ffba08", "#faa307", "#f48c06", "#e85d04", "#dc2f02"],   # sunset
]


def hex_to_rgb(color):
    """Turn '#a3f0c2' into (163, 240, 194)."""
    return (int(color[1:3], 16), int(color[3:5], 16), int(color[5:7], 16))


def blend(color, background, amount):
    """Mix a color with the background. amount=1 is full color, 0 is invisible."""
    r1, g1, b1 = hex_to_rgb(color)
    r2, g2, b2 = hex_to_rgb(background)
    r = int(r2 + (r1 - r2) * amount)
    g = int(g2 + (g1 - g2) * amount)
    b = int(b2 + (b1 - b2) * amount)
    return "#%02x%02x%02x" % (r, g, b)


def make_layers():
    """Random number of layers, each with a random number of dots."""
    layer_count = random.randint(4, 6)
    x_gap = (WIDTH - 2 * MARGIN) / (layer_count - 1)

    layers = []
    for i in range(layer_count):
        x = MARGIN + i * x_gap
        node_count = random.randint(3, 7)
        y_gap = (HEIGHT - 2 * MARGIN) / (node_count - 1)
        layer = []
        for j in range(node_count):
            layer.append((x, MARGIN + j * y_gap))
        layers.append(layer)
    return layers


def draw_circle(canvas, x, y, radius, color):
    canvas.create_oval(x - radius, y - radius, x + radius, y + radius,
                       fill=color, outline="")


def draw_dot(canvas, x, y, color):
    """One glowing dot: two soft halos, a solid core, a white center."""
    draw_circle(canvas, x, y, 24, blend(color, BACKGROUND, 0.10))
    draw_circle(canvas, x, y, 17, blend(color, BACKGROUND, 0.22))
    draw_circle(canvas, x, y, 9, color)
    draw_circle(canvas, x, y, 3, "#ffffff")


def draw_network(canvas, layers, palette):
    """Lines first, then dots on top."""
    for i in range(len(layers) - 1):
        line_color = blend(palette[i % len(palette)], BACKGROUND, 0.30)
        for (x1, y1) in layers[i]:
            for (x2, y2) in layers[i + 1]:
                canvas.create_line(x1, y1, x2, y2, fill=line_color)

    for i in range(len(layers)):
        color = palette[i % len(palette)]
        for (x, y) in layers[i]:
            draw_dot(canvas, x, y, color)


def redraw(event=None):
    """Clear the canvas and draw a brand new network."""
    canvas.delete("all")
    draw_network(canvas, make_layers(), random.choice(PALETTES))


root = tk.Tk()
root.title("Neural Bloom - click to redraw")
canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT,
                   bg=BACKGROUND, highlightthickness=0)
canvas.pack()
canvas.bind("<Button-1>", redraw)   # left click redraws

redraw()
print("Window opened. Click it to redraw. Close the window to quit.")
root.mainloop()