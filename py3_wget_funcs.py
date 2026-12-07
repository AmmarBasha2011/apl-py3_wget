"""مولّد تلقائياً — مكتبة py3_wget لـ APL.

مكتبة py3_wget للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية py3_wget، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PY3_WGET_FUNCS = {
    "بي_3_وجيت_كسوم_كسوم": "py3_wget.cksum.Cksum",
    "بي_3_وجيت_كسوم_كسوم_أضف": "py3_wget.cksum.Cksum.add",
    "بي_3_وجيت_كسوم_كسوم_جلب_حجم": "py3_wget.cksum.Cksum.get_size",
    "بي_3_وجيت_كسوم_كسوم_جلب_كسوم": "py3_wget.cksum.Cksum.get_cksum",
    "بي_3_وجيت_كسوم_كسوم_ريسيت": "py3_wget.cksum.Cksum.reset",
    "بي_3_وجيت_كسوم_كومبوت_كسوم": "py3_wget.cksum.compute_cksum",
    "بي_3_وجيت_مين_دونلود_ملف": "py3_wget.main.download_file",
    "بي_3_وجيت_مين_فاليدات_دونلود_بارامس": "py3_wget.main.validate_download_params",
    "بي_3_وجيت_مين_فاليدات_كسومس": "py3_wget.main.validate_cksums",
}

PY3_WGET_CONSTS = {
}

IMPORT_MODULES = ['py3_wget', 'py3_wget.cksum', 'py3_wget.main']
IMPORT_CHECK = r"(?<![\w.])(?:py3_wget)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PY3_WGET_HELP = [
    "# py3_wget - مكتبة py3_wget للغة APL",
]

_PY3_WGET_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _py3_wget_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PY3_WGET_CONSTS:
        return PY3_WGET_CONSTS[word]
    if word in PY3_WGET_FUNCS:
        return PY3_WGET_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PY3_WGET_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PY3_WGET_TOKEN.sub(_py3_wget_replace, text)
