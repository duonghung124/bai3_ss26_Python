from abc import ABC, abstractmethod

class Champion(ABC):
    """Lớp trừu tượng định nghĩa khung xương cho mọi quân cờ."""
    def __init__(self, champion_id, name, base_hp, base_atk):
        self.champion_id = champion_id
        self.name = name
        self.base_hp = max(base_hp, 100) 
        self.base_atk = max(base_atk, 100)

    @abstractmethod
    def calculate_skill_damage(self):
        pass

    def get_combat_power(self):
        return self.base_hp + (self.calculate_skill_damage() * 1.5)

    def __add__(self, other):
        val = other if isinstance(other, (int, float)) else other.get_combat_power()
        return self.get_combat_power() + val

    def __radd__(self, other):
        return self.__add__(other)

    def __gt__(self, other):
        return self.get_combat_power() > other.get_combat_power()

class Warrior(Champion):
    def __init__(self, champion_id, name, base_hp, base_atk, shield_bonus):
        super().__init__(champion_id, name, base_hp, base_atk)
        self.shield_bonus = shield_bonus

    def calculate_skill_damage(self):
        return (self.base_atk * 2) + self.shield_bonus

class Mage(Champion):
    def __init__(self, champion_id, name, base_hp, base_atk, ability_power):
        super().__init__(champion_id, name, base_hp, base_atk)
        self.ability_power = ability_power

    def calculate_skill_damage(self):
        return self.base_atk * self.ability_power

champion_pool = {
    "WAR01": Warrior("WAR01", "Rikkei Knight", 1200, 300, 150),
    "MAG01": Mage("MAG01", "Rikkei Wizard", 800, 500, 1.5)
}

team_ids = ["WAR01", "MAG01"]
total_power = sum(champion_pool[cid] for cid in team_ids if cid in champion_pool)
print(f"Tổng chiến lực: {total_power}")