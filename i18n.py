from __future__ import annotations
from typing import Callable

_CURRENT_LANG: str = "en"  # 시작 기본값: 영어 ("en" | "ko")
_LISTENERS: list[Callable[[str], None]] = []

STRINGS: dict[str, dict[str, str]] = {
    "en": {
        # window / top bar
        "app.title": "CalcTech — Canvas Mode, Type 'calc' to enter calculator.",
        "btn.toggle_editors.open": "Formulas ▲",
        "btn.toggle_editors.closed": "Formulas ▼",
        "btn.theme.to_light": "☀️ Light",
        "btn.theme.to_dark": "🌙 Dark",
        "status.ready": "Engine ready",
        # editor (WYSIWYG)
        "editor.reset": "Reset (Esc)",
        "editor.vis.on": "● Show",
        "editor.vis.off": "○ Hide",
        "editor.analysis": "Analyze",
        "editor.err.empty_slot": "There is still an unfilled slot (□) in the formula.",
        # features & asymptotes
        "kp.x_intercept": "X-Intercept",
        "kp.y_intercept": "Y-Intercept",
        "kp.local_max": "Local Max",
        "kp.local_min": "Local Min",
        "kp.inflection": "Inflection",
        "kp.intersection": "Intersection",
        "kp.hole": "Hole",
        "opt.keypoints": "Key Points",
        "opt.asymptotes": "Asymptotes",
        "opt.derivative": "Derivative f'(x)",
        "opt.integral": "Definite Integral",
        "opt.target.main": "Main f(x)",
        "opt.target.aux": "Aux g(x)",
        "btn.add_aux": "+ Auxiliary g(x)",
        "btn.remove_aux": "- Remove g(x)",
        "ft.v_asym": "Vertical Asymptote",
        "ft.h_asym": "Horizontal Asymptote",
        "ft.o_asym": "Oblique Asymptote",
        "ft.c_asym": "Curved Asymptote",
        "ft.asym": "Asymptote",
        "ft.max_line": "Max Line",
        "ft.mid_line": "Midline",
        "ft.min_line": "Min Line",
        "ft.envelope": "Envelope",
        "opt.target.1to1": "1:1"
    },
    "ko": {
        # window / top bar
        "app.title": "CalcTech - 캔버스 모드, `calc` 입력 시 계산기 모드 진입",
        "btn.toggle_editors.open": "수식 입력 ▲",
        "btn.toggle_editors.closed": "수식 입력 ▼",
        "btn.theme.to_light": "☀️ 라이트",
        "btn.theme.to_dark": "🌙 다크",
        "status.ready": "엔진 준비됨",
        # editor (WYSIWYG)
        "editor.reset": "초기화 (Esc)",
        "editor.vis.on": "● 표시",
        "editor.vis.off": "○ 숨김",
        "editor.analysis": "분석",
        "editor.err.empty_slot": "수식에 아직 채워지지 않은 빈칸(□)이 남아있습니다.",
        # keypoints
        "kp.x_intercept": "X절편",
        "kp.y_intercept": "Y절편",
        "kp.local_max": "극대",
        "kp.local_min": "극소",
        "kp.inflection": "변곡점",
        "kp.intersection": "교점",
        "kp.hole": "특이점(Hole)",
        "opt.keypoints": "특징점",
        "opt.asymptotes": "점근선",
        "opt.derivative": "도함수 f'(x)",
        "opt.integral": "정적분 영역",
        "opt.target.main": "주함수 기준",
        "opt.target.aux": "보조함수 기준",
        "btn.add_aux": "+ 보조함수 g(x)",
        "btn.remove_aux": "- 보조함수 제거",
        "ft.v_asym": "수직 점근선",
        "ft.h_asym": "수평 점근선",
        "ft.o_asym": "사선 점근선",
        "ft.c_asym": "곡선 점근선",
        "ft.asym": "점근선",
        "ft.max_line": "최대선",
        "ft.mid_line": "중심선",
        "ft.min_line": "최소선",
        "ft.envelope": "포락선",
        "opt.target.1to1": "1:1"
    },
}



def get_lang() -> str:
    return _CURRENT_LANG


def set_lang(lang: str) -> None:
    global _CURRENT_LANG
    if lang not in STRINGS:
        raise ValueError(f"Unsupported language: {lang}")
    if lang == _CURRENT_LANG:
        return
    _CURRENT_LANG = lang
    for cb in list(_LISTENERS):
        cb(lang)


def toggle_lang() -> str:
    new_lang = "ko" if _CURRENT_LANG == "en" else "en"
    set_lang(new_lang)
    return new_lang


def on_lang_changed(callback: Callable[[str], None]) -> None:
    if callback not in _LISTENERS:
        _LISTENERS.append(callback)


def t(key: str, **kwargs) -> str:
    table = STRINGS.get(_CURRENT_LANG, STRINGS["en"])
    text = table.get(key)
    if text is None:
        # 누락 키는 영어 폴백 → 최종적으로 키 문자열을 반환해 누락 위치 즉시 확인
        text = STRINGS["en"].get(key, key)
    return text.format(**kwargs) if kwargs else text