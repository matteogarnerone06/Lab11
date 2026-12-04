from dataclasses import dataclass


@dataclass
class Tratte:
    id  : int
    id_stazione1 : int
    id_stazione2 : int
    distanza : float
    tipo : str
    durata : str
    anno : int

    def __str__(self) -> str:
        return f"id 1 : {self.id_stazione1},id 2 : {self.id_stazione2}"

    def __hash__(self):
        return hash(self.id)

    def __repr__(self):
        return f"id 1 : {self.id_stazione1},id 2 : {self.id_stazione2}"


    def __lt__(self, other):
        return self.id_stazione1 < other.id_stazione1
