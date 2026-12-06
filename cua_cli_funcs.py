"""مولّد تلقائياً — مكتبة cua_cli لـ APL.

مكتبة cua_cli للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cua_cli، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CUA_CLI_FUNCS = {
    "كوا_كلي_بلاتفورم_مفتاح": "cua_cli.platform_key",
    "كوا_كلي_بوندليد": "cua_cli.bundled",
    "كوا_كلي_بيناري": "cua_cli.binary",
    "كوا_كلي_ذاكرة_مؤقتة_روت": "cua_cli.cache_root",
    "كوا_كلي_ريليس": "cua_cli.release",
    "كوا_كلي_فيتش": "cua_cli.fetch",
    "كوا_كلي_فيتش_خطأ": "cua_cli.FetchError",
}

CUA_CLI_CONSTS = {
    "كوا_كلي_BASE_ENV": "cua_cli.BASE_ENV",
    "كوا_كلي_CACHE_ENV": "cua_cli.CACHE_ENV",
    "كوا_كلي_EXE": "cua_cli.EXE",
    "كوا_كلي_بيناري_ENV": "cua_cli.BINARY_ENV",
    "كوا_كلي_فيريفيد": "cua_cli.VERIFIED",
}

IMPORT_MODULES = ['cua_cli']
IMPORT_CHECK = r"(?<![\w.])(?:cua_cli)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CUA_CLI_HELP = [
    "# cua_cli - مكتبة cua_cli للغة APL",
]

_CUA_CLI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _cua_cli_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CUA_CLI_CONSTS:
        return CUA_CLI_CONSTS[word]
    if word in CUA_CLI_FUNCS:
        return CUA_CLI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CUA_CLI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CUA_CLI_TOKEN.sub(_cua_cli_replace, text)
