"""مولّد تلقائياً — مكتبة mkdocstrings_python_legacy لـ APL.

مكتبة mkdocstrings_handlers للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mkdocstrings_handlers، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MKDOCSTRINGS_PYTHON_LEGACY_FUNCS = {
    "مكدوكسترينجس_هاندليرس_بيثون_ديبوج_باكاج": "mkdocstrings_handlers.python.debug.Package",
    "مكدوكسترينجس_هاندليرس_بيثون_ديبوج_برينت_ديبوج_معلومات": "mkdocstrings_handlers.python.debug.print_debug_info",
    "مكدوكسترينجس_هاندليرس_بيثون_ديبوج_جلب_ديبوج_معلومات": "mkdocstrings_handlers.python.debug.get_debug_info",
    "مكدوكسترينجس_هاندليرس_بيثون_ديبوج_جلب_فيرسيون": "mkdocstrings_handlers.python.debug.get_version",
    "مكدوكسترينجس_هاندليرس_بيثون_ديبوج_فاريابل": "mkdocstrings_handlers.python.debug.Variable",
    "مكدوكسترينجس_هاندليرس_بيثون_ديبوج_ينفيرونمينت": "mkdocstrings_handlers.python.debug.Environment",
    "مكدوكسترينجس_هاندليرس_بيثون_رينديرينج_دو_بريف_كسريف": "mkdocstrings_handlers.python.rendering.do_brief_xref",
    "مكدوكسترينجس_هاندليرس_بيثون_رينديرينج_رتّب_مفتاح_الفابيتيكال": "mkdocstrings_handlers.python.rendering.sort_key_alphabetical",
    "مكدوكسترينجس_هاندليرس_بيثون_رينديرينج_رتّب_مفتاح_ساورك": "mkdocstrings_handlers.python.rendering.sort_key_source",
    "مكدوكسترينجس_هاندليرس_بيثون_رينديرينج_رتّب_وبجيكت": "mkdocstrings_handlers.python.rendering.sort_object",
    "مكدوكسترينجس_هاندليرس_بيثون_رينديرينج_ريبويلد_كاتيجوري_ليستس": "mkdocstrings_handlers.python.rendering.rebuild_category_lists",
    "مكدوكسترينجس_هاندليرس_بيثون_هاندلير_بيثون_هاندلير": "mkdocstrings_handlers.python.handler.PythonHandler",
    "مكدوكسترينجس_هاندليرس_بيثون_هاندلير_بيثون_هاندلير_تيردون": "mkdocstrings_handlers.python.handler.PythonHandler.teardown",
    "مكدوكسترينجس_هاندليرس_بيثون_هاندلير_بيثون_هاندلير_جلب_الياسيس": "mkdocstrings_handlers.python.handler.PythonHandler.get_aliases",
    "مكدوكسترينجس_هاندليرس_بيثون_هاندلير_بيثون_هاندلير_جلب_خيارات": "mkdocstrings_handlers.python.handler.PythonHandler.get_options",
    "مكدوكسترينجس_هاندليرس_بيثون_هاندلير_بيثون_هاندلير_جلب_ينفينتوري_ورلس": "mkdocstrings_handlers.python.handler.PythonHandler.get_inventory_urls",
    "مكدوكسترينجس_هاندليرس_بيثون_هاندلير_بيثون_هاندلير_حدّث_ينف": "mkdocstrings_handlers.python.handler.PythonHandler.update_env",
    "مكدوكسترينجس_هاندليرس_بيثون_هاندلير_بيثون_هاندلير_حمّل_ينفينتوري": "mkdocstrings_handlers.python.handler.PythonHandler.load_inventory",
    "مكدوكسترينجس_هاندليرس_بيثون_هاندلير_بيثون_هاندلير_ريندير": "mkdocstrings_handlers.python.handler.PythonHandler.render",
    "مكدوكسترينجس_هاندليرس_بيثون_هاندلير_بيثون_هاندلير_كوليكت": "mkdocstrings_handlers.python.handler.PythonHandler.collect",
    "مكدوكسترينجس_هاندليرس_بيثون_هاندلير_جلب_هاندلير": "mkdocstrings_handlers.python.handler.get_handler",
}

MKDOCSTRINGS_PYTHON_LEGACY_CONSTS = {
    "مكدوكسترينجس_هاندليرس_بيثون_هاندلير_PIPE": "mkdocstrings_handlers.python.handler.PIPE",
}

IMPORT_MODULES = ['mkdocstrings_handlers', 'mkdocstrings_handlers.python.debug', 'mkdocstrings_handlers.python.handler', 'mkdocstrings_handlers.python.rendering']
IMPORT_CHECK = r"(?<![\w.])(?:mkdocstrings_handlers)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MKDOCSTRINGS_PYTHON_LEGACY_HELP = [
    "# mkdocstrings_python_legacy - مكتبة mkdocstrings_handlers للغة APL",
]

_MKDOCSTRINGS_PYTHON_LEGACY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mkdocstrings_python_legacy_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MKDOCSTRINGS_PYTHON_LEGACY_CONSTS:
        return MKDOCSTRINGS_PYTHON_LEGACY_CONSTS[word]
    if word in MKDOCSTRINGS_PYTHON_LEGACY_FUNCS:
        return MKDOCSTRINGS_PYTHON_LEGACY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MKDOCSTRINGS_PYTHON_LEGACY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MKDOCSTRINGS_PYTHON_LEGACY_TOKEN.sub(_mkdocstrings_python_legacy_replace, text)
