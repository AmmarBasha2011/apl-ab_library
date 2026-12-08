"""مولّد تلقائياً — مكتبة ab_library لـ APL.

مكتبة AB_library للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية AB_library، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AB_LIBRARY_FUNCS = {
    "AB_ليبراري_اب_تيستينج_بلوت_ب_قيمة_ديستريبوتيون": "AB_library.ab_testing.plot_p_value_distribution",
    "AB_ليبراري_اب_تيستينج_بلوت_ب_قيمة_وفير_وقت": "AB_library.ab_testing.plot_p_value_over_time",
    "AB_ليبراري_اب_تيستينج_بلوت_بفالوي_يكدف": "AB_library.ab_testing.plot_pvalue_ecdf",
    "AB_ليبراري_اب_تيستينج_تيست": "AB_library.ab_testing.ttest",
    "AB_ليبراري_اب_تيستينج_تيست_فرق": "AB_library.ab_testing.ttest_delta",
    "AB_ليبراري_اب_تيستينج_جلب_مد": "AB_library.ab_testing.get_mde",
    "AB_ليبراري_اب_تيستينج_جلب_مد_راتيو": "AB_library.ab_testing.get_mde_ratio",
    "AB_ليبراري_اب_تيستينج_زتيست_بروبورتيون": "AB_library.ab_testing.ztest_proportion",
    "AB_ليبراري_اب_تيستينج_ميثود_بينجاميني_هوتشبيرج": "AB_library.ab_testing.method_benjamini_hochberg",
}

AB_LIBRARY_CONSTS = {
}

IMPORT_MODULES = ['AB_library', 'AB_library.ab_testing']
IMPORT_CHECK = r"(?<![\w.])(?:AB_library)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AB_LIBRARY_HELP = [
    "# ab_library - مكتبة AB_library للغة APL",
]

_AB_LIBRARY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ab_library_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AB_LIBRARY_CONSTS:
        return AB_LIBRARY_CONSTS[word]
    if word in AB_LIBRARY_FUNCS:
        return AB_LIBRARY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AB_LIBRARY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AB_LIBRARY_TOKEN.sub(_ab_library_replace, text)
