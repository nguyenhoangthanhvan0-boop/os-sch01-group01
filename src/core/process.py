from dataclasses import dataclass

@dataclass
class Process:
    pid: str
    arrival: int
    burst: int
    start: int = 0
    completion: int = 0
    waiting: int = 0
    turnaround: int = 0
    response: int = 0
