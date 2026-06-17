import dataclasses

@dataclasses.dataclass
class Role:
    action = None
    bonus: int

@dataclasses.dataclass
class Building:
    production: bool
    size: int = 1

@dataclasses.dataclass
class Player:
    workers: int = 0
    product: list[int] = []
    buildings: set[Building] = set()
    doubloons: int = 0
    build_slots: int = 12



def calculate_production(p: Player,):
    for building in p.buildings:



def main():
    print("Hello from puerto!")


if __name__ == "__main__":
    main()
