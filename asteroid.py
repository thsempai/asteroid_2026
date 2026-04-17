from if3_game.engine import Sprite
from pyglet.window import key as keyboard
from math import sin, cos, radians, sqrt
from random import randint, choice

RESOLUTION = 1600, 900

class SpaceObject(Sprite):

    def __init__(self, image, position, anchor, speed=(0, 0), rotation_speed=0):
        super().__init__(image, position, anchor=anchor, collision_shape="circle")
        self.speed = speed
        self.rotation_speed = rotation_speed

    def update(self, dt):
        super().update(dt)
        mvt = self.speed[0] * dt, self.speed[1] * dt
        self.position = self.position[0] + mvt[0], self.position[1] + mvt[1]

        self.rotation += self.rotation_speed * dt

        x, y = self.position

        if x < -self.width / 2 :
            x = RESOLUTION[0] + self.width / 2
        elif x > RESOLUTION[0] + self.width / 2:
            x = -self.width / 2

        if y < -self.height / 2 :
            y = RESOLUTION[1] + self.height / 2
        elif y > RESOLUTION[1] + self.height / 2:
            y = -self.height / 2
        
        self.position = x, y
        
        
class Asteroid(SpaceObject):

    def __init__(self, position, speed, rotation_speed, level=3):
        self.level = level
        image = "assets/asteroid256.png"
        anchor = (128, 128)
        if self.level == 3:
            image = "assets/asteroid128.png"
            anchor = (64, 64)
        elif self.level == 2:
            image = "assets/asteroid64.png"
            anchor = (32, 32)
        elif self.level == 1:
            image = "assets/asteroid32.png"
            anchor = (16, 16)
        super().__init__(image, position, anchor, speed, rotation_speed)

    def on_collision(self, other):
        if isinstance(other, Bullet):
            other.destroy()
            self.destroy()
        elif isinstance(other, Spaceship):
            self.destroy()

    def destroy(self):
        super().destroy()
        if self.level > 1:
            for _ in range(10):
                sx = randint(30, 70) * choice([1, -1])
                sy = randint(30, 70) * choice([1, -1])
                speed = sx, sy
                rotation_speed = randint(-50, 50)
                asteroid = Asteroid(self.position, speed, rotation_speed, self.level-1)
                self.layer.add(asteroid)

class Spaceship(SpaceObject):

    def __init__(self, position):
        super().__init__("assets/ship.png", position, (32, 64))
        self.engine_on = False
        self.acceleration = 250  # pixels/secondes / secondes
        self.invincibility = False
        self.chrono = 0.


    def on_key_press(self, key, _):
        if key == keyboard.RIGHT:
            self.rotation_speed = 360
        elif key == keyboard.LEFT:
            self.rotation_speed = -360

        if key == keyboard.UP:
            self.engine_on = True

        if key == keyboard.SPACE:
            self.create_bullet()

    def on_key_release(self, key, _):
        if key == keyboard.RIGHT or key == keyboard.LEFT:
            self.rotation_speed = 0

        if key == keyboard.UP:
            self.engine_on = False

    def update(self, dt):
        if self.engine_on:
            angle = radians(-self.rotation + 90)
            speed_change_x = cos(angle) * self.acceleration * dt
            speed_change_y = sin(angle) * self.acceleration * dt

            self.speed = self.speed[0] + speed_change_x, self.speed[1] + speed_change_y


        if self.invincibility == True:
            self.chrono += dt
            if self.chrono >= 4.:
                self.opacity = 125
                self.invincibility = False
                self.chrono = 0.  

        super().update(dt)

    def create_bullet(self):
        angle = radians(-self.rotation + 90)

        decal = self.height / 2
        decal_x = cos(angle) * decal 
        decal_y = sin(angle) * decal 

        bullet_position = self.position[0] + decal_x, self.position[1] + decal_y
        
        bullet_velocity = 300 + sqrt(self.speed[0]**2 + self.speed[1]**2) 

        speed_x = cos(angle) * bullet_velocity
        speed_y = sin(angle) * bullet_velocity
        speed = speed_x, speed_y

        bullet = Bullet(bullet_position, speed , 2.)
        self.layer.add(bullet)

    def on_collision(self, other):
        if isinstance(other, Asteroid):
            if self.invincibility == False:
                self.opacity = 125
                self.invincibility = True
        

class Bullet(SpaceObject):

    def __init__(self, position, speed, life_time):
        super().__init__("assets/bullet.png", position, (8,8), speed)
        self.life_time = life_time
        self.chrono = 0.


    def update(self, dt):
        super().update(dt)
        self.chrono += dt

        if self.chrono >= self.life_time:
            self.destroy()
