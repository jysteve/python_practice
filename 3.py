class Player:
    def __init__ (self, name, hp, attack):
        self.name = name
        self.hp = hp
        self.attack = attack

    def attack_enemy(self, enemy):
        enemy.hp -= self.attack

class Enemy:
    def __init__ (self, name, hp):
        self.name = name
        self.hp = hp

player = Player("기사", 100, 30)
enemies = [
    Enemy("슬라임", 40),
    Enemy("고블린", 70),
    Enemy("보스", 150)
]

player.attack_enemy(enemies[0])
player.attack_enemy(enemies[1])

for enemy in enemies:
    print("이름:", enemy.name, "HP:", enemy.hp)