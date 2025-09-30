# Fondo y sprites
image bg battle = "images/bg/arena.png"
image bg menu = "images/bg/fondo.png"
image fuego = "images/mon/fuego.png"
image aqua  = "images/mon/agua.png"

# Posiciones (izquierda/derecha) y animado suave (idle)
transform spot_left:
    xalign 0.20
    yalign 0.70
    zoom 0.90

transform spot_right:
    xalign 0.80
    yalign 0.70
    zoom 0.90
    xzoom -1.0         # espejar si querés que mire “hacia” el rival (opcional)

transform idle_bob:
    yoffset 0
    linear 1.0 yoffset -8
    linear 1.0 yoffset 0
    repeat

transform victory_pose:
    xalign 0.5
    yalign 0.5
    linear 1 zoom 1.0
    linear 0.2 zoom 1.5
    repeat

# Sacudida corta (para “recibir daño”)
transform hit_shake:
    xoffset 0
    matrixcolor TintMatrix("#ff0000")
    linear 0.05 xoffset -12
    linear 0.05 xoffset 12
    linear 0.05 xoffset -8
    linear 0.05 xoffset 8
    linear 0.05 xoffset 0
    linear 0.2 matrixcolor None

# Colorear en verde cuando te curas
transform heal_flash:
    matrixcolor TintMatrix("#00ff00")
    linear 0.2 matrixcolor None
    linear 0.2 matrixcolor TintMatrix("#00ff00")
    linear 0.2 matrixcolor None