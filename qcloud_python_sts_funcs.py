"""مولّد تلقائياً — مكتبة qcloud_python_sts لـ APL.

مكتبة sts للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية sts، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

QCLOUD_PYTHON_STS_FUNCS = {
    "ستس_ستس_CI_ستس": "sts.sts.CISts",
    "ستس_ستس_CI_سكوب": "sts.sts.CIScope",
    "ستس_ستس_تولس": "sts.sts.Tools",
    "ستس_ستس_تولس_فلات_بارامس": "sts.sts.Tools.flat_params",
    "ستس_ستس_ستس": "sts.sts.Sts",
    "ستس_ستس_ستس_أضف_ريساورك": "sts.sts.Sts.add_resource",
    "ستس_ستس_ستس_بارس_باراميتيرس": "sts.sts.Sts.parse_parameters",
    "ستس_ستس_ستس_جلب_بوليسي": "sts.sts.Sts.get_policy",
    "ستس_ستس_ستس_جلب_رول_كريدينتيال": "sts.sts.Sts.get_role_credential",
    "ستس_ستس_ستس_جلب_كريدينتيال": "sts.sts.Sts.get_credential",
    "ستس_ستس_سكوب": "sts.sts.Scope",
    "ستس_ستس_سكوب_جلب_اكتيون": "sts.sts.Scope.get_action",
    "ستس_ستس_سكوب_جلب_ريساورك": "sts.sts.Scope.get_resource",
    "ستس_ستس_سكوب_جلب_شرط": "sts.sts.Scope.get_condition",
    "ستس_ستس_سكوب_جلب_قاموس": "sts.sts.Scope.get_dict",
    "ستس_ستس_سكوب_جلب_يفيكت": "sts.sts.Scope.get_effect",
    "ستس_ستس_سكوب_ضبط_اكتيون": "sts.sts.Scope.set_action",
    "ستس_ستس_سكوب_ضبط_بوكيت": "sts.sts.Scope.set_bucket",
    "ستس_ستس_سكوب_ضبط_ريجيون": "sts.sts.Scope.set_region",
    "ستس_ستس_سكوب_ضبط_ريساورك_بريفيكس": "sts.sts.Scope.set_resource_prefix",
    "ستس_ستس_سكوب_ضبط_شرط": "sts.sts.Scope.set_condition",
    "ستس_ستس_سكوب_هل_الو": "sts.sts.Scope.is_allow",
}

QCLOUD_PYTHON_STS_CONSTS = {
}

IMPORT_MODULES = ['sts', 'sts.sts']
IMPORT_CHECK = r"(?<![\w.])(?:sts)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

QCLOUD_PYTHON_STS_HELP = [
    "# qcloud_python_sts - مكتبة sts للغة APL",
]

_QCLOUD_PYTHON_STS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _qcloud_python_sts_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in QCLOUD_PYTHON_STS_CONSTS:
        return QCLOUD_PYTHON_STS_CONSTS[word]
    if word in QCLOUD_PYTHON_STS_FUNCS:
        return QCLOUD_PYTHON_STS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def QCLOUD_PYTHON_STS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _QCLOUD_PYTHON_STS_TOKEN.sub(_qcloud_python_sts_replace, text)
