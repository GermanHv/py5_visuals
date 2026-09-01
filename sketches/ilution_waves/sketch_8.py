# Animación de ilusion_waves
import py5

def dibujar_fila(y, offset_x, color_par, color_impar, t, velocidad, invertir=False):
    py5.push_matrix()
    if invertir:
        py5.translate(980, y)
        py5.scale(-1, 1)
        y = 0

    c1 = py5.color(*color_par)
    c2 = py5.color(*color_impar)

    for n in range(1, 155):
        x = n * 10 + offset_x

        # n * PI  -> los pares y los impares quedan siempre en fases opuestas
        # t * vel -> hace que ese intercambio ocurra de forma continua, sin saltos
        fase = py5.sin(n * py5.PI + t * velocidad)
        cantidad = (fase + 1) / 2  # normaliza de -1..1 a 0..1

        py5.fill(py5.lerp_color(c1, c2, cantidad))
        py5.ellipse(x, y, n*5, 150)

    py5.pop_matrix()


def setup():
    py5.size(980, 1050)


def draw():
    py5.background(224)
    t = py5.frame_count

    offset_x = -180

    dibujar_fila(75,  offset_x, (178, 102, 255), (102, 0, 104), t, 0.04)
    dibujar_fila(225, offset_x, (255, 0, 0), (255, 153, 153), t, 0.05, True)
    dibujar_fila(375, offset_x, (51, 153, 255), (0, 255, 255), t, 0.03)
    dibujar_fila(525, offset_x, (255, 255, 0), (255, 128, 0), t, 0.06, True)
    dibujar_fila(675, offset_x, (0, 102, 0), (0, 204, 0), t, 0.035)
    dibujar_fila(825, offset_x, (255, 0, 127), (255, 204, 229), t, 0.045, True)
    dibujar_fila(975, offset_x, (255, 0, 180), (170, 255, 0), t, 0.05, True)


py5.run_sketch()