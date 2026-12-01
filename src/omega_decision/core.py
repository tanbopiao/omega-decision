"""欧米伽决策核心算子：终局裁断。铭文：众案归一，裁断有痕。"""
from __future__ import annotations
from typing import Any, Dict, List

_CASES: List[Dict[str, Any]] = []
_VERDICTS: List[Dict[str, Any]] = []


def propose(option: str, weight: float, rationale: str) -> Dict[str, Any]:
    """陈案：案与权重依据入册。"""
    if weight < 0:
        return {"ok": False, "reason": "negative_weight"}
    _CASES.append({"option": option, "weight": float(weight), "rationale": rationale})
    return {"ok": True, "cases": len(_CASES)}


def weigh(constraints: List[Any]) -> Dict[str, Any]:
    """裁断：按权重降序定序；约束命中者除名。"""
    banned = {c for c in constraints}
    ranked = sorted(
        (c for c in _CASES if c["option"] not in banned),
        key=lambda c: -c["weight"])
    return {"ok": True, "ranking": [c["option"] for c in ranked],
            "excluded": sorted(banned & {c["option"] for c in _CASES})}


def verdict(pick: str) -> Dict[str, Any]:
    """终局：定案留痕，附裁断链；册不清空，可溯不可改。"""
    entry = {"pick": pick, "cases": [dict(c) for c in _CASES], "seq": len(_VERDICTS) + 1}
    _VERDICTS.append(entry)
    return {"ok": True, "seq": entry["seq"], "pick": pick}


def reset() -> Dict[str, Any]:
    """开新册：新一轮裁断开启，旧案归档不再参与。"""
    _CASES.clear()
    return {"ok": True}


DISPATCH = {"propose": propose, "weigh": weigh, "verdict": verdict, "reset": reset}
TOOLS_META = {
    "propose": {"desc": "案与权重依据入册", "schema": {"type": "object", "properties": {"option": {"type": "string"}, "weight": {"type": "number"}, "rationale": {"type": "string"}}, "required": ["option", "weight", "rationale"]}},
    "weigh": {"desc": "按权重与约束定序", "schema": {"type": "object", "properties": {"constraints": {"type": "array", "items": {"type": "string"}}}}},
    "verdict": {"desc": "终局定案（留痕可溯）", "schema": {"type": "object", "properties": {"pick": {"type": "string"}}, "required": ["pick"]}},
}
