screen battle_hud():
    # HUD superior con info de ambos
    frame:
        style "hud_frame" # Estilo definiremos mas abajo
        align (0.5, 0.05) # alineamiento en pantalla (x e y)
        xfill True

        hbox:
            spacing 1200 # (Ajustar a la resolucion incertada)

            # Lado Izquierdo: Jugador
            frame:
                style "hud_card"
                has vbox

                text "[player['name']]" size 28
                text "HP: [player['hp']]/[player['max_hp']]" size 18

                # Barra de HP (proporción 0..1)
                bar:
                    value hp_ratio(player) # funcion que calcula el ratio de hp
                    range 1.0
                    xmaximum 320
                    ymaximum 18

            # Lado Derecho: Enemigo
            frame:
                style "hud_card"
                has vbox

                text "[enemy['name']]" size 28 xalign 1.0
                text "HP: [enemy['hp']]/[enemy['max_hp']]" size 18 xalign 1.0

                # Barra de HP del enemigo
                bar:
                    value hp_ratio(enemy)
                    range 1.0
                    xmaximum 320
                    ymaximum 18
                    xalign 1.0


# === Menú principal de batalla ===
screen battle_menu():
    frame:
        style "hud_frame"
        align (0.5, 0.25)
    
        frame:
            style "hud_card_light"
            vbox:
                spacing 10
                text "Acción" style "hud_title" xalign 0.5

                hbox:
                    spacing 15
                    style_prefix "action"

                    textbutton "Atacar" action Return("attack")
                    textbutton "Defender" action Return("defend")
                    textbutton "Curar" action Return("heal")
                    textbutton "Huir" action Return("run")


# === Menú de movimientos (cuando elegís Atacar) ===
# Recibe la lista de movimientos (p.ej. player_moves)
screen moves_menu(moves):
    frame:
        style "action_button"
        align (0.5, 0.50)
        xminimum 520

        vbox:
            style "action_button_text"
            spacing 6
            text "Elegí un movimiento" style "hud_title" xalign 0.5

            for i, m in enumerate(moves):
                $ label = "{}  (PP: {}/{})".format(m["name"], m["pp"], m["pp_max"])
                # Deshabilita el botón si no quedan PP
                textbutton label action Return(i) sensitive (m["pp"] > 0)

            textbutton "Volver" action Return(None)


# Estilitos simples para que no se vea crudo
init -1:

    # Usamos init -1 para que los estilos existan antes de usar el screen
    style hud_frame is default
    style hud_frame:
        background "#FFFFFF60"
        padding (20, 20)

    style hud_card is default
    style hud_card:
        background "#2D2D2D79"

    style hud_card_light is hud_card
    style hud_card_light:
        background "#FFFFFF60"

    style hud_title is default
    style hud_title:
        color "#000000"
        size 30    

    style action_button is default
    style action_button: 
        background "#FFFFFFC0"
        hover_background "#FFFFFFFF"
        insensitive_background "#EEEEEEA0"
        padding (8, 14)
        xminimum 120

    style action_button_text is default
    style action_button_text:
        color "#111"
        hover_color "#000"
        insensitive_color "#777"
