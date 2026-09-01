# Bucles
import py5

def dibujar_fila(y, offset_x, color_par, color_impar, invertir=False):
    py5.push_matrix()
    if invertir:
        py5.translate(980, y)  # te posicionas en la esquina donde quieres el "espejo"
        py5.scale(-1, 1)         # invierte el eje X
        y = 0

    for n in range(1, 155):
        x = n * 10 + offset_x
        if n % 2 == 0:
            py5.fill(*color_par)
        else:
            py5.fill(*color_impar)
        py5.ellipse(x, y, n*5, 150)

    py5.pop_matrix()


def setup ():
    py5.size(980, 1050)
    py5.background(224)

    offset_x = -180  # cuánto "recorto" el inicio puntiagudo

    # numbers = [1, 2, 3, 4, 5]
    # for n in numbers:
    #     py5.ellipse(n * 10, 250, n * 12, 50)

    # Morado - verde
    dibujar_fila(75, offset_x, (178, 102, 255), (102, 0, 104))

    # Rojo - azul
    dibujar_fila(225, offset_x, (255, 0, 0), (255, 153, 153), True)

    #azul electrico
    dibujar_fila(375, offset_x, (51, 153, 255), (0, 255, 255))


    # Amarillo - naranja
    dibujar_fila(525, offset_x, (255, 255, 0), (255, 128, 0), True)

    # verde
    dibujar_fila(675, offset_x, (0, 102, 0), (0, 204, 0))

    # Rosa
    dibujar_fila(825, offset_x, (255, 0, 127), (255, 204, 229), True)

    # magenta- verde lima
    dibujar_fila(975, offset_x, (255, 0, 180), (170, 255, 0))


py5.run_sketch()