import tkinter as tk
import random
import pygame  # Untuk musik dan efek suara

class GameObject(object):
    def __init__(self, canvas, item):
        self.canvas = canvas
        self.item = item

    def get_position(self):
        return self.canvas.coords(self.item)

    def move(self, x, y):
        self.canvas.move(self.item, x, y)

    def delete(self):
        self.canvas.delete(self.item)

class Ball(GameObject):
    def __init__(self, canvas, x, y):
        self.radius = 10
        self.direction = [1, -1]
        self.speed = 8
        self.fire_mode = False
        self.fire_timer = 0  # Timer untuk bola api (dalam frame, misal 200 frame = ~10 detik pada 50ms loop)
        self.trail = []  # List untuk trail bola api
        item = canvas.create_oval(x - self.radius, y - self.radius,
                                  x + self.radius, y + self.radius,
                                  fill='white')
        super(Ball, self).__init__(canvas, item)

    def update(self):
        # Simpan posisi sebelumnya untuk trail
        prev_x = (self.get_position()[0] + self.get_position()[2]) / 2
        prev_y = (self.get_position()[1] + self.get_position()[3]) / 2

        coords = self.get_position()
        width = self.canvas.winfo_width()
        height = self.canvas.winfo_height()
        if coords[0] <= 0 or coords[2] >= width:
            self.direction[0] *= -1
        if coords[1] <= 0:
            self.direction[1] *= -1
        x = self.direction[0] * self.speed
        y = self.direction[1] * self.speed
        self.move(x, y)

        # Update trail jika fire mode
        if self.fire_mode:
            self.fire_timer -= 1
            if self.fire_timer <= 0:
                self.fire_mode = False
                self.canvas.itemconfig(self.item, fill='white')  # Kembali ke warna normal
                # Hapus trail
                for trail_item in self.trail:
                    self.canvas.delete(trail_item)
                self.trail = []
            else:
                # Tambah trail
                curr_x = (self.get_position()[0] + self.get_position()[2]) / 2
                curr_y = (self.get_position()[1] + self.get_position()[3]) / 2
                trail_item = self.canvas.create_line(prev_x, prev_y, curr_x, curr_y, fill='orange', width=3)
                self.trail.append(trail_item)
                # Batasi panjang trail (misal 10 segmen)
                if len(self.trail) > 10:
                    self.canvas.delete(self.trail.pop(0))

    def collide(self, game_objects):
        coords = self.get_position()
        x = (coords[0] + coords[2]) * 0.5
        if len(game_objects) > 1:
            self.direction[1] *= -1
            self.speed += 0.5
        elif len(game_objects) == 1:
            game_object = game_objects[0]
            obj_coords = game_object.get_position()
            if isinstance(game_object, Paddle):
                if x > obj_coords[2]:
                    self.direction[0] = 1
                elif x < obj_coords[0]:
                    self.direction[0] = -1
                else:
                    self.direction[1] *= -1
                self.speed += 0.5
            elif isinstance(game_object, Brick):
                if not self.fire_mode:
                    self.direction[1] *= -1
                game_object.hit()

class Paddle(GameObject):
    def __init__(self, canvas, x, y):
        self.width = 80
        self.height = 10
        self.ball = None
        self.speed = 15
        item = canvas.create_rectangle(x - self.width / 2,
                                       y - self.height / 2,
                                       x + self.width / 2,
                                       y + self.height / 2,
                                       fill='#FFB643')
        super(Paddle, self).__init__(canvas, item)

    def set_ball(self, ball):
        self.ball = ball

    def move(self, offset):
        coords = self.get_position()
        width = self.canvas.winfo_width()
        if coords[0] + offset >= 0 and coords[2] + offset <= width:
            super(Paddle, self).move(offset, 0)
            if self.ball is not None:
                self.ball.move(offset, 0)

class Brick(GameObject):
    COLORS = {1: '#4535AA', 2: '#ED639E', 3: '#8FE1A2'}

    def __init__(self, canvas, x, y, hits):
        self.width = 75
        self.height = 20
        self.hits = hits
        color = Brick.COLORS[hits]
        item = canvas.create_rectangle(x - self.width / 2,
                                       y - self.height / 2,
                                       x + self.width / 2,
                                       y + self.height / 2,
                                       fill=color, tags='brick')
        super(Brick, self).__init__(canvas, item)

    def hit(self):
        self.hits -= 1
        if self.hits == 0:
            self.delete()
        else:
            self.canvas.itemconfig(self.item, fill=Brick.COLORS[self.hits])

class PowerUp(GameObject):
    TYPES = {'fire': 'red', 'double': 'blue'}

    def __init__(self, canvas, x, y, type_):
        self.type_ = type_
        color = PowerUp.TYPES[type_]
        item = canvas.create_oval(x - 10, y - 10, x + 10, y + 10, fill=color, tags='powerup')
        super(PowerUp, self).__init__(canvas, item)

    def update(self):
        self.move(0, 5)

class Game(tk.Frame):
    def __init__(self, master):
        super(Game, self).__init__(master)
        self.lives = 3
        self.score = 0
        self.level = 1
        self.width = 610
        self.height = 400
        self.canvas = tk.Canvas(self, bg='#D6D1F5',
                                width=self.width,
                                height=self.height)
        self.canvas.pack()
        self.pack()

        pygame.mixer.init()
        self.load_sounds()

        self.items = {}
        self.balls = []
        self.powerups = []
        self.paddle = Paddle(self.canvas, self.width / 2, 326)
        self.items[self.paddle.item] = self.paddle
        self.create_level()

        self.hud = None
        self.score_text = None
        self.level_text = None
        self.setup_game()
        self.canvas.focus_set()
        self.canvas.bind('<Left>', lambda _: self.paddle.move(-self.paddle.speed))
        self.canvas.bind('<Right>', lambda _: self.paddle.move(self.paddle.speed))

    def load_sounds(self):
        try:
            self.bg_music = pygame.mixer.Sound('background.mp3')
            self.bounce_sound = pygame.mixer.Sound('bounce.wav')
            self.break_sound = pygame.mixer.Sound('break.wav')
            self.win_sound = pygame.mixer.Sound('win.wav')
            self.lose_sound = pygame.mixer.Sound('lose.wav')
        except FileNotFoundError:
            print("File musik tidak ditemukan.")
            self.bg_music = None
            self.bounce_sound = None
            self.break_sound = None
            self.win_sound = None
            self.lose_sound = None

    def play_bg_music(self):
        if self.bg_music:
            self.bg_music.play(-1)

    def stop_bg_music(self):
        if self.bg_music:
            self.bg_music.stop()

    def create_level(self):
        rows = 3 + self.level
        for y in range(50, 50 + rows * 20, 20):
            hits = min(3, self.level)
            for x in range(5, self.width - 5, 75):
                self.add_brick(x + 37.5, y, hits)

    def setup_game(self):
        self.add_ball()
        self.update_hud()
        self.text = self.draw_text(300, 200, 'Press Space to start')
        self.canvas.bind('<space>', lambda _: self.start_game())

    def add_ball(self):
        if self.balls:
            for ball in self.balls:
                ball.delete()
        paddle_coords = self.paddle.get_position()
        x = (paddle_coords[0] + paddle_coords[2]) * 0.5
        ball = Ball(self.canvas, x, 310)
        self.balls = [ball]
        self.paddle.set_ball(ball)

    def add_brick(self, x, y, hits):
        brick = Brick(self.canvas, x, y, hits)
        self.items[brick.item] = brick

    def draw_text(self, x, y, text, size='40'):
        font = ('Forte', size)
        return self.canvas.create_text(x, y, text=text, font=font)

    def update_hud(self):
        lives_text = f'Lives: {self.lives}'
        score_text = f'Score: {self.score}'
        level_text = f'Level: {self.level}'
        if self.hud is None:
            self.hud = self.draw_text(50, 20, lives_text, 15)
            self.score_text = self.draw_text(300, 20, score_text, 15)
            self.level_text = self.draw_text(550, 20, level_text, 15)
        else:
            self.canvas.itemconfig(self.hud, text=lives_text)
            self.canvas.itemconfig(self.score_text, text=score_text)
            self.canvas.itemconfig(self.level_text, text=level_text)

    def start_game(self):
        self.canvas.unbind('<space>')
        self.canvas.delete(self.text)
        self.paddle.ball = None
        self.play_bg_music()
        self.game_loop()

    def game_loop(self):
        self.check_collisions()
        self.update_powerups()
        num_bricks = len(self.canvas.find_withtag('brick'))
        if num_bricks == 0:
            self.stop_balls()
            self.stop_bg_music()
            if self.win_sound:
                self.win_sound.play()
            self.draw_text(300, 200, f'Level {self.level} Complete! Press Space for next level')
            self.canvas.bind('<space>', lambda _: self.next_level())
        else:
            balls_fallen = all(ball.get_position()[3] >= self.height for ball in self.balls)
            if balls_fallen:
                self.stop_balls()
                self.stop_bg_music()
                if self.lose_sound:
                    self.lose_sound.play()
                self.lives -= 1
                if self.lives < 0:
                    self.draw_text(300, 200, 'You Lose! Game Over!')
                    self.draw_text(300, 230, 'Press R to restart', 20)
                    self.canvas.bind('<r>', lambda _: self.restart_game())
                else:
                    self.after(1000, self.setup_game)
            else:
                for ball in self.balls:
                    ball.update()
                self.after(50, self.game_loop)

    def stop_balls(self):
        for ball in self.balls:
            ball.speed = None

    def next_level(self):
        self.canvas.unbind('<space>')
        self.canvas.delete('all')
        self.level += 1
        self.balls = []
        self.powerups = []
        self.items = {}
        self.paddle = Paddle(self.canvas, self.width / 2, 326)
        self.items[self.paddle.item] = self.paddle
        self.create_level()
        self.hud = None
        self.score_text = None
        self.level_text = None
        self.setup_game()

    def check_collisions(self):
        for ball in self.balls[:]:
            ball_coords = ball.get_position()
            items = self.canvas.find_overlapping(*ball_coords)
            objects = [self.items[x] for x in items if x in self.items]
            ball.collide(objects)
            for obj in objects:
                if isinstance(obj, Brick) and obj.hits == 0:
                    if self.break_sound:
                        self.break_sound.play()
                    self.score += 10
                    if random.random() < 0.1:
                        pu_type = random.choice(['fire', 'double'])
                        pu = PowerUp(self.canvas, obj.get_position()[0], obj.get_position()[1], pu_type)
                        self.powerups.append(pu)
                        self.items[pu.item] = pu
                    self.update_hud()
                elif isinstance(obj, Paddle):
                    if self.bounce_sound:
                        self.bounce_sound.play()

        paddle_coords = self.paddle.get_position()
        for pu in self.powerups[:]:
            pu_coords = pu.get_position()
            if (pu_coords[2] >= paddle_coords[0] and pu_coords[0] <= paddle_coords[2] and
                pu_coords[3] >= paddle_coords[1] and pu_coords[1] <= paddle_coords[3]):
                self.activate_powerup(pu)
                pu.delete()
                self.powerups.remove(pu)
                del self.items[pu.item]

    def update_powerups(self):
        for pu in self.powerups[:]:
            pu.update()
            if pu.get_position()[3] > self.height:
                pu.delete()
                self.powerups.remove(pu)
                del self.items[pu.item]

    def activate_powerup(self, powerup):
        if powerup.type_ == 'fire':
            for ball in self.balls:
                ball.fire_mode = True
                ball.fire_timer = 200  # Durasi ~10 detik (200 frame x 50ms)
                ball.canvas.itemconfig(ball.item, fill='red')
        elif powerup.type_ == 'double':
            if len(self.balls) < 2:
                ball = self.balls[0]
                new_ball = Ball(self.canvas, ball.get_position()[0], ball.get_position()[1])
                new_ball.direction = [-ball.direction[0], ball.direction[1]]
                self.balls.append(new_ball)

    def restart_game(self):
        self.canvas.unbind('<r>')
        self.canvas.delete('all')
        self.lives = 3
        self.score = 0
        self.level = 1
        self.balls = []
        self.powerups = []
        self.items = {}
        self.paddle = Paddle(self.canvas, self.width / 2, 326)
        self.items[self.paddle.item] = self.paddle
        self.create_level()
        self.hud = None
        self.score_text = None
        self.level_text = None
        self.setup_game()

if __name__ == '__main__':
    root = tk.Tk()
    root.title('Break those Bricks!')
    game = Game(root)
    game.mainloop()
