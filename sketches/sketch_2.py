import py5

def setup():
    py5.size(980, 980) # size of the drawing window
    py5.background(200, 0, 200) # background color

    py5.rect_mode(py5.CENTER) # set rectangle mode to center
    py5.fill(0, 200, 200) # fill color for shapes
    # py5.no_stroke()
    py5.stroke(0, 0, 200) # stroke color for shapes
    py5.stroke_weight(5) # stroke weight for shapes
    py5.rect(py5.width/2, py5.height/2, 100, 50) # (x, y, width, height)

    py5.no_stroke()
    py5.fill(255) # 255 is white 0 black 128 grey
    py5.ellipse(200, 200, 300, 100) # (x, y, width, height)

py5.run_sketch()