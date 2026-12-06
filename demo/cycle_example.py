"""
Simple demonstration of the Kapital OS cycle logic.
This is a local helper — the real system runs via Grok agents.
"""

from dataclasses import dataclass
from typing import Literal

Verdict = Literal["KILL", "TEST", "BUILD", "SCALE", "WAIT", "INSUFFICIENT_DATA"]

@dataclass
class Opportunity:
    name: str
    hypothesis: str
    estimated_cac: float
    estimated_ltv: float
    evidence_strength: int  # 0-10

def evaluate(opp: Opportunity) -> Verdict:
    if opp.evidence_strength < 3:
        return "INSUFFICIENT_DATA"
    if opp.estimated_ltv / opp.estimated_cac < 2:
        return "KILL"
    if opp.evidence_strength < 6:
        return "TEST"
    if opp.estimated_ltv / opp.estimated_cac < 5:
        return "BUILD"
    return "SCALE"

if __name__ == "__main__":
    demo = Opportunity(
        name="Example digital product",
        hypothesis="Migrants in DE will buy a B1-B2 Anki deck for care work",
        estimated_cac=8.0,
        estimated_ltv=45.0,
        evidence_strength=4,
    )
    print(f"Opportunity: {demo.name}")
    print(f"Verdict: {evaluate(demo)}")
