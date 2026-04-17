from if3_game.engine import init, Game, Layer

from asteroid import RESOLUTION, Spaceship, Asteroid, Bullet

from random import randint, choice


init(RESOLUTION, "Asteroid")

spaceship = Spaceship((800, 450))

main_layer = Layer()
main_layer.add(spaceship)

for _ in range(9):
    x = randint(64, 736)
    y = randint(64, 536)

    while x > 186 and x < 614 and y > 136 and y < 464:
        x = randint(64, 736)
        y = randint(64, 536)

    asteroid_position = (x, y)
    

    sx = randint(30, 700) * choice([1, -1])
    sy = randint(30, 700) * choice([1, -6])
    speed = sx, sy
    rotation_speed = randint(-50, 50)
    asteroid = Asteroid(asteroid_position, speed, rotation_speed)
    main_layer.add(asteroid)



game = Game()

game.add(main_layer)

game.debug = True
game.run()

