"""مولّد تلقائياً — مكتبة tidyexc لـ APL.

مكتبة tidyexc للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية tidyexc، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TIDYEXC_FUNCS = {
    "تيديكسك_عروض_اعكس_عرض": "tidyexc.views.reverse_view",
    "تيديكسك_عروض_بيانات_عرض": "tidyexc.views.data_view",
    "تيديكسك_عروض_معلومات_عرض": "tidyexc.views.info_view",
    "تيديكسك_عروض_معلومات_عرض_أدرج": "tidyexc.views.info_view.insert",
    "تيديكسك_عروض_معلومات_عرض_ليرس": "tidyexc.views.info_view.layers",
    "تيديكسك_عروض_نيستيد_بيانات_عرض": "tidyexc.views.nested_data_view",
    "تيديكسك_عروض_نيستيد_بيانات_عرض_سطّح": "tidyexc.views.nested_data_view.flatten",
    "تيديكسك_وتيلس_بروبيرتي_ياد": "tidyexc.utils.property_iadd",
    "تيديكسك_وتيلس_سطّح": "tidyexc.utils.flatten",
    "تيديكسك_وتيلس_فقط_ريس": "tidyexc.utils.only_raise",
    "تيديكسك_وتيلس_قائمة_ياد": "tidyexc.utils.list_iadd",
    "تيديكسك_وتيلس_ياد_ميكسين": "tidyexc.utils.iadd_mixin",
    "تيديكسك_وتيلس_يفال_تيمبلات": "tidyexc.utils.eval_template",
    "تيديكسك_يكسك_خطأ": "tidyexc.exc.Error",
    "تيديكسك_يكسك_خطأ_أضف_معلومات": "tidyexc.exc.Error.add_info",
    "تيديكسك_يكسك_خطأ_اسحب_معلومات": "tidyexc.exc.Error.pop_info",
    "تيديكسك_يكسك_خطأ_امسح_معلومات": "tidyexc.exc.Error.clear_info",
    "تيديكسك_يكسك_خطأ_بوت_معلومات": "tidyexc.exc.Error.put_info",
    "تيديكسك_يكسك_خطأ_بوش_معلومات": "tidyexc.exc.Error.push_info",
}

TIDYEXC_CONSTS = {
}

IMPORT_MODULES = ['tidyexc', 'tidyexc.exc', 'tidyexc.utils', 'tidyexc.views']
IMPORT_CHECK = r"(?<![\w.])(?:tidyexc)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TIDYEXC_HELP = [
    "# tidyexc - مكتبة tidyexc للغة APL",
]

_TIDYEXC_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _tidyexc_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TIDYEXC_CONSTS:
        return TIDYEXC_CONSTS[word]
    if word in TIDYEXC_FUNCS:
        return TIDYEXC_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TIDYEXC_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TIDYEXC_TOKEN.sub(_tidyexc_replace, text)
