# pyright: reportUndefinedVariable=false
# Platformer simples em PgZero — som e música ligados

import math
import random
from pygame import Rect
from pgzero.builtins import keyboard, keys, music, sounds  # screen é injetado pelo PgZero

# ----------------- CONFIG -----------------
WIDTH, HEIGHT = 800, 600
GRAVITY = 0.5
JUMP_STRENGTH = -12
PLAYER_SPEED = 3
ENEMY_SPEED = 1

# ----------------- STATE ------------------
MENU = 0
PLAYING = 1
game_state = MENU
music_enabled = True
sound_enabled = True

# ----------------- ENTITIES ----------------
class Player:
    def __init__(self, x, y):
        self.x = x; self.y = y
        self.width = 32; self.height = 32
        self.vel_x = 0; self.vel_y = 0
        self.on_ground = False
        self.frame = 0; self.timer = 0
        self.facing_right = True

    def update(self):
        # animação simples
        self.timer += 1
        if self.timer >= 10:
            self.timer = 0
            self.frame = (self.frame + 1) % 4

        # movimento lateral
        if keyboard.left:
            self.vel_x = -PLAYER_SPEED; self.facing_right = False
        elif keyboard.right:
            self.vel_x = PLAYER_SPEED; self.facing_right = True
        else:
            self.vel_x = 0

        # pulo
        if (keyboard.space or keyboard.up) and self.on_ground:
            self.vel_y = JUMP_STRENGTH
            if sound_enabled:
                try: sounds.jump.play()
                except Exception: pass

        # gravidade
        self.vel_y += GRAVITY

        # aplica movimento
        self.x += self.vel_x
        self.y += self.vel_y

        # limites de tela
        self.x = max(0, min(self.x, WIDTH - self.width))

        # colisão com plataformas (por cima)
        self.on_ground = False
        for p in platforms:
            if (self.x < p.x + p.width and self.x + self.width > p.x and
                self.y + self.height > p.y and self.y + self.height < p.y + p.height + 10):
                self.y = p.y - self.height
                self.vel_y = 0
                self.on_ground = True
                break

        # caiu? respawna
        if self.y > HEIGHT + 200:
            self.x, self.y = 100, 400
            self.vel_x = self.vel_y = 0
            if sound_enabled:
                try: sounds.hit.play()
                except Exception: pass

    def draw(self):
        # “sprite” com retângulos/cores alternadas
        color = "blue" if self.frame < 2 else "darkblue"
        screen.draw.filled_rect(Rect(self.x, self.y, self.width, self.height), color)
        # olhos
        eye = "white"
        if self.facing_right:
            screen.draw.filled_rect(Rect(self.x + 20, self.y + 8, 4, 4), eye)
            screen.draw.filled_rect(Rect(self.x + 26, self.y + 8, 4, 4), eye)
        else:
            screen.draw.filled_rect(Rect(self.x + 2, self.y + 8, 4, 4), eye)
            screen.draw.filled_rect(Rect(self.x + 8, self.y + 8, 4, 4), eye)

class Enemy:
    def __init__(self, x, y, patrol_start, patrol_end):
        self.x = x; self.y = y
        self.width = 24; self.height = 24
        self.start = patrol_start; self.end = patrol_end
        self.dir = 1; self.frame = 0; self.timer = 0

    def update(self):
        # animação simples
        self.timer += 1
        if self.timer >= 15:
            self.timer = 0
            self.frame = (self.frame + 1) % 3
        # patrulha
        self.x += self.dir * ENEMY_SPEED
        if self.x <= self.start: self.x = self.start; self.dir = 1
        if self.x >= self.end:   self.x = self.end;   self.dir = -1

    def draw(self):
        palette = ["red", "darkred", "orange"]
        screen.draw.filled_rect(Rect(self.x, self.y, self.width, self.height), palette[self.frame])

class Platform:
    def __init__(self, x, y, w, h):
        self.x = x; self.y = y; self.width = w; self.height = h
    def draw(self):
        screen.draw.filled_rect(Rect(self.x, self.y, self.width, self.height), "green")

class Button:
    def __init__(self, x, y, w, h, text, action):
        self.rect = Rect(x, y, w, h)
        self.text = text
        self.action = action
        self.hover = False
    def update(self, pos): self.hover = self.rect.collidepoint(pos)
    def draw(self):
        base = "lightgray" if self.hover else "gray"
        screen.draw.filled_rect(self.rect, base)
        screen.draw.rect(self.rect, "black")
        screen.draw.text(self.text, center=self.rect.center, fontsize=24, color="black")

# ----------------- WORLD -----------------
player = Player(100, 400)
platforms = [
    Platform(0, 550, 800, 50),
    Platform(200, 450, 150, 20),
    Platform(400, 350, 150, 20),
    Platform(600, 250, 150, 20),
    Platform(50, 300, 100, 20),
]
enemies = [
    Enemy(250, 426, 200, 350),
    Enemy(450, 326, 400, 550),
    Enemy(650, 226, 600, 750),
]

# ----------------- MENU ACTIONS -----------------
def start_game():
    global game_state
    game_state = PLAYING
    if music_enabled:
        try:
            music.play("bgm")         # music/bgm.ogg|mp3
            music.set_volume(0.8)
        except Exception:
            pass

def toggle_music():
    global music_enabled
    music_enabled = not music_enabled
    try:
        if music_enabled:
            music.play("bgm"); music.set_volume(0.8)
        else:
            music.stop()
    except Exception:
        pass

def quit_game():
    raise SystemExit

buttons = [
    Button(300, 200, 200, 50, "Start Game", start_game),
    Button(300, 270, 200, 50, "Music: ON", toggle_music),
    Button(300, 340, 200, 50, "Quit", quit_game),
]

# ----------------- LOOP -----------------
def on_mouse_move(pos):
    if game_state == MENU:
        for b in buttons:
            b.update(pos)

def on_mouse_down(pos):
    global game_state
    if game_state == MENU:
        for b in buttons:
            if b.rect.collidepoint(pos):
                if sound_enabled:
                    try: sounds.click.play()
                    except Exception: pass
                b.action()

def on_key_down(key):
    global game_state
    if game_state == PLAYING and key == keys.ESCAPE:
        if music_enabled:
            try: music.stop()
            except Exception: pass
        game_state = MENU

def update():
    global game_state
    if game_state == MENU:
        buttons[1].text = f"Music: {'ON' if music_enabled else 'OFF'}"
    elif game_state == PLAYING:
        player.update()
        for e in enemies: e.update()
        # colisão jogador x inimigo
        for e in enemies:
            if (player.x < e.x + e.width and player.x + player.width > e.x and
                player.y < e.y + e.height and player.y + player.height > e.y):
                player.x, player.y = 100, 400
                player.vel_x = player.vel_y = 0
                if sound_enabled:
                    try: sounds.hit.play()
                    except Exception: pass
                break

def draw():
    screen.clear()
    if game_state == MENU:
        screen.fill("lightblue")
        screen.draw.text("PLATFORMER GAME", center=(WIDTH//2, 100), fontsize=48, color="black")
        screen.draw.text("Setas para mover • Espaço pula", center=(WIDTH//2, 150), fontsize=22, color="black")
        for b in buttons: b.draw()
    elif game_state == PLAYING:
        screen.fill("skyblue")
        for p in platforms: p.draw()
        for e in enemies: e.draw()
        player.draw()
        screen.draw.text("ESC - Menu", (10, 10), fontsize=20, color="black")
