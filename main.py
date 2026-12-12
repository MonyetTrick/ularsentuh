from kivy.app import App
from kivy.uix.widget import Widget
from kivy.graphics import Color, Rectangle
from kivy.clock import Clock
from kivy.core.window import Window
from random import randint

CELL = 30
COLS = 15
ROWS = 20

class SnakeGame(Widget):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.reset()
        Clock.schedule_interval(self.update, 0.15)
        Window.bind(on_touch_down=self.on_touch)

    def reset(self):
        self.snake = [(7, 10), (6, 10), (5, 10)]
        self.dir = (1, 0)
        self.next_dir = (1, 0)
        self.spawn_food()
        self.score = 0
        self.over = False

    def spawn_food(self):
        while True:
            f = (randint(0, COLS-1), randint(0, ROWS-1))
            if f not in self.snake:
                self.food = f
                break

    def on_touch(self, win, touch):
        if self.over:
            self.reset()
            return
        # Sentuh kiri/kanan/atas/bawah untuk belok
        cx, cy = self.center
        dx, dy = touch.x - cx, touch.y - cy
        if abs(dx) > abs(dy):
            self.next_dir = (1, 0) if dx > 0 else (-1, 0)
        else:
            self.next_dir = (0, 1) if dy > 0 else (0, -1)

    def update(self, dt):
        if self.over:
            self.draw()
            return
        # Cegah putar balik
        if (self.next_dir[0] * -1, self.next_dir[1] * -1) != self.dir:
            self.dir = self.next_dir
        head = (self.snake[0][0] + self.dir[0], self.snake[0][1] + self.dir[1])
        if head[0] < 0 or head[0] >= COLS or head[1] < 0 or head[1] >= ROWS or head in self.snake:
            self.over = True
            return
        self.snake.insert(0, head)
        if head == self.food:
            self.score += 1
            self.spawn_food()
        else:
            self.snake.pop()
        self.draw()

    def draw(self):
        self.canvas.clear()
        with self.canvas:
            Color(0.1, 0.1, 0.1)
            Rectangle(pos=self.pos, size=self.size)
            ox = (self.width - COLS*CELL)/2
            oy = (self.height - ROWS*CELL)/2
            Color(1, 0.2, 0.2)
            Rectangle(pos=(ox + self.food[0]*CELL, oy + self.food[1]*CELL), size=(CELL-2, CELL-2))
            Color(0.2, 1, 0.4)
            for s in self.snake:
                Rectangle(pos=(ox + s[0]*CELL, oy + s[1]*CELL), size=(CELL-2, CELL-2))

class UlarApp(App):
    def build(self):
        return SnakeGame()

if __name__ == '__main__':
    UlarApp().run()
  
