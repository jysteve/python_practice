player = {
    "name": "용사",
    "hp": 70,
    "attack": 25,
    "items": ["포션"]
}

monster = {
    "name": "슬라임",
    "hp": 50,
    "attack": 30
}

def take_damage(hp, damage):
    hp = hp - damage

    if hp < 0:
        hp = 0

    return hp

def heal(hp, amount):
    new_hp = hp + amount

    if new_hp > 100:
        new_hp = 100

    return new_hp

monster["hp"] = take_damage(monster["hp"], player["attack"])
player["hp"] = take_damage(player["hp"], monster["attack"])

if player["hp"] < 50 and "포션" in player["items"]:
    player["hp"] = heal(player["hp"], 30)
    player["items"].remove("포션")

print("슬라임의 남은 체력:", monster["hp"])
print("용사의 남은 체력:", player["hp"])
print("남은 아이템:", player["items"])