"""مولّد تلقائياً — مكتبة icu4py لـ APL.

مكتبة icu4py للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية icu4py، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ICU4PY_FUNCS = {
    "يكو_4_بي_بريكيرس_أساس_بريكير": "icu4py.breakers.BaseBreaker",
    "يكو_4_بي_بريكيرس_أساس_بريكير_سيجمينتس": "icu4py.breakers.BaseBreaker.segments",
    "يكو_4_بي_بريكيرس_تشاراكتير_بريكير": "icu4py.breakers.CharacterBreaker",
    "يكو_4_بي_بريكيرس_سطر_بريكير": "icu4py.breakers.LineBreaker",
    "يكو_4_بي_بريكيرس_سينتينك_بريكير": "icu4py.breakers.SentenceBreaker",
    "يكو_4_بي_بريكيرس_كلمة_بريكير": "icu4py.breakers.WordBreaker",
    "يكو_4_بي_لغة_لغة": "icu4py.locale.Locale",
    "يكو_4_بي_ميساجيفورمات_ميساج_فورمات": "icu4py.messageformat.MessageFormat",
    "يكو_4_بي_ميساجيفورمات_ميساج_فورمات_فورمات": "icu4py.messageformat.MessageFormat.format",
}

ICU4PY_CONSTS = {
    "يكو_4_بي_TYPE_تشيكينج": "icu4py.TYPE_CHECKING",
}

IMPORT_MODULES = ['icu4py', 'icu4py.breakers', 'icu4py.locale', 'icu4py.messageformat']
IMPORT_CHECK = r"(?<![\w.])(?:icu4py)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ICU4PY_HELP = [
    "# icu4py - مكتبة icu4py للغة APL",
]

_ICU4PY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _icu4py_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ICU4PY_CONSTS:
        return ICU4PY_CONSTS[word]
    if word in ICU4PY_FUNCS:
        return ICU4PY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ICU4PY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ICU4PY_TOKEN.sub(_icu4py_replace, text)
