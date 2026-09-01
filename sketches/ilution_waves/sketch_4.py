# Animación de ilution_waves
# Bucles
import py5

def dibujar_fila(y, offset_x, color_par, color_impar, t, velocidad, invertir=False):
    py5.push_matrix()
    if invertir:
        py5.translate(980, y)  # te posicionas en la esquina donde quieres el "espejo"
        py5.scale(-1, 1)         # invierte el eje X
        y = 0

    c1 = py5.color(*color_par)
    c2 = py5.color(*color_impar)
    
    for n in range(1, 155):
        x = n * 10 + offset_x
        # onda: cada elipse tiene una fase distinta según su posición (n)
        # y el tiempo (t) hace que esa fase se desplace -> efecto de "ola" de color
        fase = py5.sin(n * 0.3 + t * velocidad)
        cantidad = (fase + 1) / 2  # normaliza de -1..1 a 0..1
        color_actual = py5.lerp_color(c1, c2, cantidad)

        py5.fill(color_actual)
        py5.ellipse(x, y, n*5, 150)

    py5.pop_matrix()


def setup ():
    py5.size(980, 1050)

def draw():
    py5.background(224)
    t = py5.frame_count  # contador que aumenta solo, frame tras frame

    offset_x = -180  

    # Morado - verde
    dibujar_fila(75,offset_x , (178, 102, 255), (102, 0, 104), t, 0.05)

    # Rojo - azul
    dibujar_fila(225,offset_x , (255, 0, 0), (255, 153, 153), t, 0.07, True)

    #azul electrico
    dibujar_fila(375, offset_x, (51, 153, 255), (0, 255, 255), t, 0.04)

    # Amarillo - naranja
    dibujar_fila(525, offset_x, (255, 255, 0), (255, 128, 0), t, 0.06, True)

    # verde
    dibujar_fila(675, offset_x, (0, 102, 0), (0, 204, 0), t, 0.05)

    # Rosa
    dibujar_fila(825, offset_x, (255, 0, 127), (255, 204, 229), t, 0.07, True)

    # magenta- verde lima
    dibujar_fila(975, offset_x, (255, 0, 180), (170, 255, 0), t, 0.08, True)


py5.run_sketch()