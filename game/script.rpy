# Esto se ejecuta antes del juego. Podés ajustar config si querés.

screen main_menu_personalizado():
    vbox:
        align (0.5, 0.8)   
        spacing 20

        textbutton "Empezar pelea" action Jump("battle_setup")
        textbutton "Salir" action Return()

label start:
    # Limpiamos pantalla y damos la bienvenida
    scene bg menu:
        size (config.screen_width, config.screen_height)
        fit "cover"
    with dissolve

    "¡Bienvenido/a a BattlePoke! \nClick para continuar."

    # Menú inicial mínimo
    call screen main_menu_personalizado