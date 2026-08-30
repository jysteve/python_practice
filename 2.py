class Player:
    def __init__(self, name, hp, attack):
        self.name = name
        self.hp = hp
        self.attack = attack
    def show_status(self):
        print("이름:", self.name, "HP:", self.hp)
    def take_damage(self, damage):
        self.hp -= damage

player = Player("기사", 100, 30)
player.show_status()
player.take_damage(25)
player.show_status()