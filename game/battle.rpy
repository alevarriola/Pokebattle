init python:
    import random

    # ---- Criaturas (stats base) ----
    PLAYER_BASE = {
        "name": "FuegoMon",
        "max_hp": 50,
        "attack": 12,
        "defense": 6,
    }
    ENEMY_BASE = {
        "name": "AquaMon",
        "max_hp": 48,
        "attack": 11,
        "defense": 7,
    }

    # ---- Movimientos base (plantillas) ----
    # type: "attack" = hace daño | "heal" = cura
    # power: para ataque = daño base; para curar = HP que recupera
    PLAYER_MOVES_BASE = [
        {"name": "Golpe", "type": "attack", "power": 10, "pp_max": 20},
        {"name": "Llama", "type": "attack", "power": 14, "pp_max": 10},
        {"name": "Curar", "type": "heal",   "power": 12, "pp_max": 5},
    ]

    ENEMY_MOVES_BASE = [
        {"name": "Mordida", "type": "attack", "power": 11, "pp_max": 20},
        {"name": "Chorro",  "type": "attack", "power": 13, "pp_max": 10},
        {"name": "Curar",   "type": "heal",   "power": 10, "pp_max": 4},
    ]

    # ---- Estado mutable de una batalla (se rellena en reset_battle) ----
    player = {}
    enemy = {}
    player_moves = []
    enemy_moves = []

    # Acciones elegidas en cada turno (se llenan en player_turn / enemy_turn)
    chosen_action = None
    enemy_action  = None

    # Flags de turno/defensa (los usaremos en pasos siguientes)
    whose_turn = "player"       # "player" | "enemy"
    player_defending = False
    enemy_defending  = False

    def enemy_valid_attack_indexes():
        """Índices de movimientos de ataque del enemigo con PP > 0."""
        return [i for i, m in enumerate(enemy_moves) if m["type"] == "attack" and m["pp"] > 0]

    def pick_enemy_action_basic():
        """
        IA simple:
        - Si HP < 30% y puede curar, cura.
        - Si puede atacar, 70% atacar, 30% defender.
        - Si no puede atacar ni curar, defender.
        """
        # ¿Puede curar?
        heal_idx = first_heal_index(enemy_moves)
        low_hp = (enemy["hp"] / float(enemy["max_hp"])) < 0.30

        if low_hp and heal_idx is not None:
            return {"actor": "enemy", "type": "heal", "move_index": heal_idx}

        # ¿Puede atacar?
        atk_idxs = [i for i, m in enumerate(enemy_moves) if m["type"] == "attack" and m["pp"] > 0]
        if atk_idxs:
            if random.random() < 0.70:
                return {"actor": "enemy", "type": "attack", "move_index": random.choice(atk_idxs)}
            else:
                return {"actor": "enemy", "type": "defend"}

        # Último recurso
        return {"actor": "enemy", "type": "defend"}

    # ---- Helpers ----
    def _deep_copy_moves(base_list):
        """Copia movimientos y agrega el contador de PP actual."""
        return [{"name": m["name"], 
                "type": m["type"], 
                "power": m["power"], 
                "pp_max": m["pp_max"], 
                "pp": m["pp_max"]}  # PP actual arranca en el máximo
                for m in base_list]

    def _clone_stats(base_stats):
        """Copia stats y setea hp actual = max_hp."""
        return {
            "name":   base_stats["name"],
            "max_hp": base_stats["max_hp"],
            "hp":     base_stats["max_hp"],
            "attack": base_stats["attack"],
            "defense":base_stats["defense"],
        }

    def reset_battle():
        """Reinicia todo el estado de la pelea."""
        global player, enemy, player_moves, enemy_moves
        global whose_turn, player_defending, enemy_defending

        player = _clone_stats(PLAYER_BASE)
        enemy  = _clone_stats(ENEMY_BASE)

        player_moves = _deep_copy_moves(PLAYER_MOVES_BASE)
        enemy_moves  = _deep_copy_moves(ENEMY_MOVES_BASE)

        # Turno arranca del jugador, sin defensa activa
        whose_turn = "player"
        player_defending = False
        enemy_defending  = False

    def hp_ratio(creature):
        """Devuelve la proporción de vida (entre 0.0 y 1.0)."""

        # Evitar división por cero: si el máximo de vida es 0 o negativo
        if creature["max_hp"] <= 0:
            return 0.0

        # Calcular la fracción de vida actual sobre la máxima
        hp_actual = float(creature["hp"])
        hp_maximo = float(creature["max_hp"])
        ratio = hp_actual / hp_maximo

        # Asegurar que el valor esté entre 0.0 y 1.0
        if ratio < 0.0:
            ratio = 0.0
        if ratio > 1.0:
            ratio = 1.0

        return ratio

    # --- utilidades PP / selección de movimientos ---
    def first_heal_index(moves):
        """Devuelve el índice del primer movimiento de curar con PP > 0; o None si no hay."""
        for i, m in enumerate(moves):
            if m["type"] == "heal" and m["pp"] > 0:
                return i
        return None

    def has_pp(moves, idx):
        return 0 <= idx < len(moves) and moves[idx]["pp"] > 0

    # --- cálculo de daño ---
    def calc_damage(attacker, defender, move_power, defender_is_defending):
        """
        Fórmula simple: ataque + poder - defensa + variación (-2..+2).
        Aplica defensa: mitad de daño si defender_is_defending.
        Nunca menos de 1 si el resultado >0.
        """
        base = attacker["attack"] + move_power - defender["defense"]
        var  = random.randint(-2, 2)
        dmg  = base + var
        if defender_is_defending:
            dmg = int(round(dmg * 0.5))

        # mínimo: si sale <=0, hacemos 1 (salvo que todo sea <=0 y quieras permitir 0)
        dmg = max(1, dmg)
        # No puede exceder HP actual
        dmg = min(dmg, defender["hp"])
        return dmg

    # --- aplicar acciones concretas ---
    def apply_attack(attacker, attacker_moves, move_index, defender, defender_flag_name):
        """
        Aplica un ataque:
        - consume PP
        - calcula daño (con defensa del oponente)
        - limpia la defensa del oponente (defensa dura 1 golpe)
        Devuelve (ok, mensaje)
        """
        global player_defending, enemy_defending

        if not has_pp(attacker_moves, move_index):
            return False, "¡No quedan PP para ese movimiento!"

        m = attacker_moves[move_index]
        # consumir PP
        m["pp"] -= 1

        # ¿el defensor estaba defendiendo?
        is_def = (enemy_defending if defender_flag_name == "enemy_defending" else player_defending)

        dmg = calc_damage(attacker, defender, m["power"], is_def)
        defender["hp"] -= dmg

        # defensa se consume tras el golpe
        if defender_flag_name == "enemy_defending":
            enemy_defending = False
        else:
            player_defending = False

        msg = "{} usó {} ({} de daño).".format(attacker["name"], m["name"], dmg)
        return True, msg

    def apply_heal(creature, moves):
        """
        Usa el primer movimiento de curar con PP>0:
        - consume PP
        - cura sin pasar max_hp
        Devuelve (ok, mensaje)
        """
        idx = first_heal_index(moves)
        if idx is None:
            return False, "{} no tiene curaciones disponibles.".format(creature["name"])

        m = moves[idx]
        if m["pp"] <= 0:
            return False, "No quedan PP para curar."

        m["pp"] -= 1
        amount = m["power"]
        before = creature["hp"]
        creature["hp"] = min(creature["hp"] + amount, creature["max_hp"])
        healed = creature["hp"] - before
        return True, "{} se curó ( +{} HP ).".format(creature["name"], healed)

    def apply_defend(is_player):
        """Activa defensa de un solo golpe para el actor indicado."""
        global player_defending, enemy_defending
        if is_player:
            player_defending = True
            return "Te pones en defensa (mitiga el próximo golpe)."
        else:
            enemy_defending = True
            return "AquaMon se pone en defensa."



label battle_setup:
    # Prepara todos los datos para una batalla nueva
    $ reset_battle()

    scene bg battle:
        size (config.screen_width, config.screen_height)
        fit "cover"
    with fade

    # Mostramos el HUD encima de la escena
    show screen battle_hud

    show fuego at spot_left, idle_bob
    show aqua  at spot_right, idle_bob

    "¡La batalla va a comenzar!"
    jump player_turn

label player_turn:
    $ action = renpy.call_screen("battle_menu")

    if action == "attack":
        $ move_index = renpy.call_screen("moves_menu", player_moves)
        if move_index is None:
            jump player_turn

        # Aplicar ataque del jugador
        $ ok, msg = apply_attack(player, player_moves, move_index, enemy, "enemy_defending")
        if not ok:
            "[msg]"
            jump player_turn

        show aqua at spot_right, hit_shake
        play sound "audio/hit.mp3"
        "[msg]"

        # ¿cayó el enemigo?
        if enemy["hp"] <= 0:
            jump victory

    elif action == "defend":
        $ msg = apply_defend(True)
        "[msg]"

    elif action == "heal":
        $ ok, msg = apply_heal(player, player_moves)

        show fuego at spot_left, heal_flash
        play sound "audio/heal.mp3"
        "[msg]"
        

    elif action == "run":
        "Intentas huir..."
        jump run_away

    else:
        # Acción inesperada → reintentar
        jump player_turn

    jump enemy_turn


label enemy_turn:
    # Elegir acción
    $ enemy_action = pick_enemy_action_basic()

    if enemy_action["type"] == "attack":
        $ idx = enemy_action["move_index"]
        $ ok, msg = apply_attack(enemy, enemy_moves, idx, player, "player_defending")
        if not ok:
            "AquaMon intentó atacar, pero no tenía PP."
        else:
            show fuego at spot_left, hit_shake
            play sound "audio/hit.mp3"
            "[msg]"

        if player["hp"] <= 0:
            jump defeat

    elif enemy_action["type"] == "defend":
        $ msg = apply_defend(False)
        "[msg]"

    elif enemy_action["type"] == "heal":
        $ ok, msg = apply_heal(enemy, enemy_moves)

        show aqua at spot_right, heal_flash
        play sound "audio/heal.mp3"
        "[msg]"

    else:
        "AquaMon titubea…"

    jump check_end

label check_end:
    # Chequeamos si alguien quedó sin HP
    if player["hp"] <= 0:
        jump defeat
    if enemy["hp"] <= 0:
        jump victory

    # Si nadie cayó, sigue el ciclo
    jump player_turn

label run_away:
    hide screen battle_hud
    scene black
    with fade
    "Escapas de la batalla."
    menu:
        "Volver al inicio":
            jump start
        "Reintentar batalla":
            jump battle_setup

label victory:
    hide screen battle_hud
    scene black
    with fade
    
    show fuego at victory_pose
    "¡Victoria! Tu equipo ganó."
    hide fuego

    menu:
        "Reintentar batalla":
            jump battle_setup
        "Volver al inicio":
            jump start

label defeat:
    hide screen battle_hud
    scene black
    with fade

    show aqua at victory_pose
    "Has sido derrotado…"
    hide aqua

    menu:
        "Reintentar batalla":
            jump battle_setup
        "Volver al inicio":
            jump start