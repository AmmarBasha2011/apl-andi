"""مولّد تلقائياً — مكتبة andi لـ APL.

مكتبة andi للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية andi، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ANDI_FUNCS = {
    "اندي_اندي_بلان": "andi.andi.Plan",
    "اندي_اندي_بلان_2": "andi.andi.plan",
    "اندي_اندي_بلان_فينال_كوارجس": "andi.andi.Plan.final_kwargs",
    "اندي_اندي_كوارجس_سبيك": "andi.andi.KwargsSpec",
    "اندي_اندي_كوارجس_سبيك_كوارجس": "andi.andi.KwargsSpec.kwargs",
    "اندي_اندي_كوستوم_بويلدير": "andi.andi.CustomBuilder",
    "اندي_اندي_ينسبيكت": "andi.andi.inspect",
    "اندي_تيبيوتيلس_جلب_اتحاد_ارجس": "andi.typeutils.get_union_args",
    "اندي_تيبيوتيلس_جلب_بارتيال_باوند_ارجس": "andi.typeutils.get_partial_bound_args",
    "اندي_تيبيوتيلس_جلب_جلوبالنس": "andi.typeutils.get_globalns",
    "اندي_تيبيوتيلس_جلب_كالابل_فونك_وبج": "andi.typeutils.get_callable_func_obj",
    "اندي_تيبيوتيلس_جلب_نوع_هينتس_ويث_يكستراس": "andi.typeutils.get_type_hints_with_extras",
    "اندي_تيبيوتيلس_جلب_ونانوتاتيد_بارامس": "andi.typeutils.get_unannotated_params",
    "اندي_تيبيوتيلس_ستريب_انوتاتيد": "andi.typeutils.strip_annotated",
    "اندي_تيبيوتيلس_هل_اتحاد": "andi.typeutils.is_union",
    "اندي_تيبيوتيلس_هل_تيبينج_انوتاتيد": "andi.typeutils.is_typing_annotated",
    "اندي_تيبيوتيلس_يسوبكلاس_ساف": "andi.typeutils.issubclass_safe",
    "اندي_يرورس_سيكليك_ديبيندينسي_ير_كاس": "andi.errors.CyclicDependencyErrCase",
    "اندي_يرورس_لاكينج_انوتاتيون_ير_كاس": "andi.errors.LackingAnnotationErrCase",
    "اندي_يرورس_نون_بروفيدابل_خطأ": "andi.errors.NonProvidableError",
    "اندي_يرورس_نون_ينجيكتابل_ور_يكستيرنال_ير_كاس": "andi.errors.NonInjectableOrExternalErrCase",
}

ANDI_CONSTS = {
}

IMPORT_MODULES = ['andi', 'andi.andi', 'andi.errors', 'andi.typeutils']
IMPORT_CHECK = r"(?<![\w.])(?:andi)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ANDI_HELP = [
    "# andi - مكتبة andi للغة APL",
]

_ANDI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _andi_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ANDI_CONSTS:
        return ANDI_CONSTS[word]
    if word in ANDI_FUNCS:
        return ANDI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ANDI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ANDI_TOKEN.sub(_andi_replace, text)
