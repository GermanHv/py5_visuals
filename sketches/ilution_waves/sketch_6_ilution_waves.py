# Animación de ilution_waves
# Bucles
import py5

GRABAR = False  # cámbialo a True cuando quieras exportar frames

def dibujar_fila(y, offset_x, color_par, color_impar, t, frames, invertir=False):
    py5.push_matrix()
    if invertir:
        py5.translate(980, y)  # te posicionas en la esquina donde quieres el "espejo"
        py5.scale(-1, 1)         # invierte el eje X
        y = 0
        # cada "frames_por_paso" frames, se intercambian los colores -> se ve como si el patrón avanzara una posición
    paso = (t // frames) % 2

    for n in range(1, 155):
        x = n * 10 + offset_x
        indice = (n + paso) % 2  # alternancia fina, elipse por elipse

        if indice == 0:
            py5.fill(*color_par)
        else:
            py5.fill(*color_impar)

        py5.ellipse(x, y, n*5, 150)

    py5.pop_matrix()


def setup ():
    py5.size(980, 1050)

def draw():
    py5.background(224)
    t = py5.frame_count  # contador que aumenta solo, frame tras frame

    offset_x = -180  

    # Morado - verde
    dibujar_fila(75,offset_x , (178, 102, 255), (102, 0, 104), t, 14)

    # Rojo - azul
    dibujar_fila(225,offset_x , (255, 0, 0), (255, 153, 153), t, 18, True)

    #azul electrico
    dibujar_fila(375, offset_x, (51, 153, 255), (0, 255, 255), t, 12)

    # Amarillo - naranja
    dibujar_fila(525, offset_x, (255, 255, 0), (255, 128, 0), t, 20, True)

    # verde
    dibujar_fila(675, offset_x, (0, 102, 0), (0, 204, 0), t, 15)

    # Rosa
    dibujar_fila(825, offset_x, (255, 0, 127), (255, 204, 229), t, 17, True)

    # magenta- verde lima
    dibujar_fila(975, offset_x, (255, 0, 180), (170, 255, 0), t, 13)

    if GRABAR:
        if py5.frame_count <= 350:  # 300 frames ≈ 5 segundos a 60fps
            py5.save_frame("/home/vortixe/py5-visuals/exports/frames/frame_ilution_waves_####.png")
        else:
            py5.exit_sketch()  # cierra solo cuando termina

py5.run_sketch()