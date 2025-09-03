class ObjectComponent:
    """
    Base class for all components.
    """

    def __init__(self, position, area):
        self.area = area
        self.position = position


class WalkableComponent(ObjectComponent):
    """
    Component that can be walked on.
    """

    def __init__(self, position, area):
        super().__init__(position, area)
        self.walkability = True


class SwimableComponent(ObjectComponent):
    """
    Component that can be swimmed on.
    """

    def __init__(self, position, area):
        super().__init__(position, area)
        self.swimability = True


class InteractableComponent(ObjectComponent):
    """
    A component with which you can interact.
    """

    def __init__(self, position, area):
        super().__init__(position, area)
        self.interactability = True


class LifeObjectComponent(InteractableComponent):
    """
    A component with life points.
    """

    def __init__(self, position, area, max_health, health, player):
        super().__init__(position, area)
        self.max_health = max_health
        self.health = health
        self.player = player

    def take_damage(self, damage):
        """
        A method that takes damage from an enemy.
        """
        self.health -= damage
        if self.health <= 0:
            print("Object destroyed")
        return self.health


class MobileObjectComponent(LifeObjectComponent):
    """
    A component that is mobile.
    """

    def __init__(self, position, area, max_health, health, player, speed, direction):
        super().__init__(position, area, max_health, health, player)
        self.speed = speed
        self.direction = direction

    def turn(self, value):
        self.direction = value
        print(f"Object turned {value}")


class WalkingObjectComponent(MobileObjectComponent):
    def __init__(self, position, area, max_health, health, player, speed, direction):
        super().__init__(position, area, max_health, health, player, speed, direction)

    def walk(self, surface, vector):
        if surface.walkability:
            self.position = (self.position[0] + vector[0], self.position[1] + vector[1])


class SwimmingObjectComponent(MobileObjectComponent):
    def __init__(self, position, area, max_health, health, player, speed, direction):
        super().__init__(position, area, max_health, health, player, speed, direction)

    def swim(self, surface, vector):
        if surface.swimability:
            self.position = (self.position[0] + vector[0], self.position[1] + vector[1])


class ResourceComponent(InteractableComponent):
    def __init__(self, position, area, amount, resource_type):
        super().__init__(position, area)
        self.resource_amount = amount
        self.resource_type = resource_type

    def get_gathered(self, amount):
        gathered = min(amount, self.resource_amount)


class CombatComponent(LifeObjectComponent):
    def __init__(self, position, area, max_health, health, player, damage, attack_range, min_range):
        super().__init__(position, area, max_health, health, player)
        self.damage = damage
        self.attack_range = attack_range
        self.min_range = min_range

    def attack(self, damage, target):
        target.take_damage(damage)


