"""
my first sketch with py5
- Domestika
- Alexandre Villares
"""
import py5

def setup():
    py5.size(400, 400) # size of the drawing window

def draw():
    py5.ellipse(py5.mouse_x, py5.mouse_y, 30, 30)

py5.run_sketch()