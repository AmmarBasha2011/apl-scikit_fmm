"""مولّد تلقائياً — مكتبة scikit_fmm لـ APL.

مكتبة skfmm للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية skfmm، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SCIKIT_FMM_FUNCS = {
    "سكفم_بفم_بر_بروسيس_ارجس": "skfmm.pfmm.pre_process_args",
    "سكفم_بفم_بوست_بروسيس_نتيجة": "skfmm.pfmm.post_process_result",
    "سكفم_بفم_ترافيل_وقت": "skfmm.pfmm.travel_time",
    "سكفم_بفم_ديستانك": "skfmm.pfmm.distance",
    "سكفم_بفم_يكستينسيون_فيلوسيتيس": "skfmm.pfmm.extension_velocities",
    "سكفم_تيست": "skfmm.test",
    "سكفم_تيستينج": "skfmm.testing",
    "سكفم_فيب_فيب": "skfmm.pheap.pheap",
    "سكفم_كفم_ك_فاست_مارتشير": "skfmm.cfmm.cFastMarcher",
}

SCIKIT_FMM_CONSTS = {
    "سكفم_بفم_FAR": "skfmm.pfmm.FAR",
    "سكفم_بفم_MASK": "skfmm.pfmm.MASK",
    "سكفم_بفم_ترافيل_TIME": "skfmm.pfmm.TRAVEL_TIME",
    "سكفم_بفم_ديستانك_2": "skfmm.pfmm.DISTANCE",
    "سكفم_بفم_فروزين": "skfmm.pfmm.FROZEN",
    "سكفم_بفم_نارو": "skfmm.pfmm.NARROW",
    "سكفم_بفم_يكستينسيون_فيلوسيتي": "skfmm.pfmm.EXTENSION_VELOCITY",
}

IMPORT_MODULES = ['skfmm', 'skfmm.cfmm', 'skfmm.heap', 'skfmm.pfmm', 'skfmm.pheap']
IMPORT_CHECK = r"(?<![\w.])(?:skfmm)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SCIKIT_FMM_HELP = [
    "# scikit_fmm - مكتبة skfmm للغة APL",
]

_SCIKIT_FMM_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _scikit_fmm_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SCIKIT_FMM_CONSTS:
        return SCIKIT_FMM_CONSTS[word]
    if word in SCIKIT_FMM_FUNCS:
        return SCIKIT_FMM_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SCIKIT_FMM_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SCIKIT_FMM_TOKEN.sub(_scikit_fmm_replace, text)
