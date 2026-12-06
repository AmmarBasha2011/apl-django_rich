"""مولّد تلقائياً — مكتبة django_rich لـ APL.

مكتبة django_rich للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية django_rich، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DJANGO_RICH_FUNCS = {
    "دجانجو_ريتش_ماناجيمينت_ريتش_كوماند": "django_rich.management.RichCommand",
    "دجانجو_ريتش_ماناجيمينت_ريتش_كوماند_ماك_ريتش_كونسول": "django_rich.management.RichCommand.make_rich_console",
    "دجانجو_ريتش_ماناجيمينت_ريتش_كوماند_يكسيكوت": "django_rich.management.RichCommand.execute",
    "دجانجو_ريتش_ماناجيمينت_كوماندس_شيل_كوماند": "django_rich.management.commands.shell.Command",
    "دجانجو_ريتش_ماناجيمينت_كوماندس_شيل_كوماند_جلب_اوتو_يمبورتس": "django_rich.management.commands.shell.Command.get_auto_imports",
    "دجانجو_ريتش_ماناجيمينت_كوماندس_شيل_كوماند_هاندل": "django_rich.management.commands.shell.Command.handle",
}

DJANGO_RICH_CONSTS = {
}

IMPORT_MODULES = ['django_rich', 'django_rich.management', 'django_rich.management.commands.shell']
IMPORT_CHECK = r"(?<![\w.])(?:django_rich)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DJANGO_RICH_HELP = [
    "# django_rich - مكتبة django_rich للغة APL",
]

_DJANGO_RICH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _django_rich_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DJANGO_RICH_CONSTS:
        return DJANGO_RICH_CONSTS[word]
    if word in DJANGO_RICH_FUNCS:
        return DJANGO_RICH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DJANGO_RICH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DJANGO_RICH_TOKEN.sub(_django_rich_replace, text)
