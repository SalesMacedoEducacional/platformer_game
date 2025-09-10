# sound_check.py — teste mínimo de áudio PgZero
import pgzrun

WIDTH, HEIGHT = 520, 160
TITLE = "PgZero Audio Check"

def draw():
    screen.clear()
    screen.draw.text("J: jump  H: hit  C: click  M: music  S: stop",
                     (10, 60), fontsize=28, color="black")

def on_key_down(key):
    if key == keys.J:
        try:
            sounds.jump.play(); print("SFX jump: OK")
        except Exception as e:
            print("SFX jump: MISSING ->", e)
    elif key == keys.H:
        try:
            sounds.hit.play(); print("SFX hit: OK")
        except Exception as e:
            print("SFX hit: MISSING ->", e)
    elif key == keys.C:
        try:
            sounds.click.play(); print("SFX click: OK")
        except Exception as e:
            print("SFX click: MISSING ->", e)
    elif key == keys.M:
        try:
            music.play("bgm"); music.set_volume(0.8); print("MUSIC bgm: OK")
        except Exception as e:
            print("MUSIC bgm: MISSING ->", e)
    elif key == keys.S:
        try:
            music.stop(); print("MUSIC stopped")
        except Exception:
            pass

pgzrun.go()
