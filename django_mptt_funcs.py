"""مولّد تلقائياً — مكتبة django_mptt لـ APL.

مكتبة mptt للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mptt، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DJANGO_MPTT_FUNCS = {
    "مبت_ابس_مبت_إعداد": "mptt.apps.MpttConfig",
    "مبت_الريدي_ريجيستيريد": "mptt.AlreadyRegistered",
    "مبت_تيمبلاتيتاجس_مبت_تاجس_تري_مسار": "mptt.templatetags.mptt_tags.tree_path",
    "مبت_تيمبلاتيتاجس_مبت_تاجس_تري_معلومات": "mptt.templatetags.mptt_tags.tree_info",
    "مبت_تيمبلاتيتاجس_مبت_تاجس_دريلدون_تري_فور_نود_نود": "mptt.templatetags.mptt_tags.DrilldownTreeForNodeNode",
    "مبت_تيمبلاتيتاجس_مبت_تاجس_دريلدون_تري_فور_نود_نود_ريندير": "mptt.templatetags.mptt_tags.DrilldownTreeForNodeNode.render",
    "مبت_تيمبلاتيتاجس_مبت_تاجس_دو_دريلدون_تري_فور_نود": "mptt.templatetags.mptt_tags.do_drilldown_tree_for_node",
    "مبت_تيمبلاتيتاجس_مبت_تاجس_ذاكرة_مؤقتة_تري_تشيلدرين": "mptt.templatetags.mptt_tags.cache_tree_children",
    "مبت_تيمبلاتيتاجس_مبت_تاجس_ريكورس_تري_نود": "mptt.templatetags.mptt_tags.RecurseTreeNode",
    "مبت_تيمبلاتيتاجس_مبت_تاجس_ريكورس_تري_نود_ريندير": "mptt.templatetags.mptt_tags.RecurseTreeNode.render",
    "مبت_تيمبلاتيتاجس_مبت_تاجس_ريكورسيتري": "mptt.templatetags.mptt_tags.recursetree",
    "مبت_تيمبلاتيتاجس_مبت_تاجس_فول_تري_فور_موديل": "mptt.templatetags.mptt_tags.full_tree_for_model",
    "مبت_تيمبلاتيتاجس_مبت_تاجس_فول_تري_فور_موديل_نود": "mptt.templatetags.mptt_tags.FullTreeForModelNode",
    "مبت_تيمبلاتيتاجس_مبت_تاجس_فول_تري_فور_موديل_نود_ريندير": "mptt.templatetags.mptt_tags.FullTreeForModelNode.render",
    "مبت_ريجيستير": "mptt.register",
    "مبت_كومبات_مخزّن_فيلد_قيمة": "mptt.compat.cached_field_value",
    "مبت_كويريسيتس_تري_كويري_ضبط": "mptt.querysets.TreeQuerySet",
    "مبت_كويريسيتس_تري_كويري_ضبط_اس_ماناجير": "mptt.querysets.TreeQuerySet.as_manager",
    "مبت_كويريسيتس_تري_كويري_ضبط_جلب_انسيستورس": "mptt.querysets.TreeQuerySet.get_ancestors",
    "مبت_كويريسيتس_تري_كويري_ضبط_جلب_ديسيندانتس": "mptt.querysets.TreeQuerySet.get_descendants",
    "مبت_كويريسيتس_تري_كويري_ضبط_جلب_مخزّن_تريس": "mptt.querysets.TreeQuerySet.get_cached_trees",
    "مبت_ماناجيرس_SQ_عدد": "mptt.managers.SQCount",
    "مبت_ماناجيرس_تري_ماناجير": "mptt.managers.TreeManager",
    "مبت_ماناجيرس_تري_ماناجير_أدرج_نود": "mptt.managers.TreeManager.insert_node",
    "مبت_ماناجيرس_تري_ماناجير_أضف_ريلاتيد_عدد": "mptt.managers.TreeManager.add_related_count",
    "مبت_ماناجيرس_تري_ماناجير_بارتيال_ريبويلد": "mptt.managers.TreeManager.partial_rebuild",
    "مبت_ماناجيرس_تري_ماناجير_بويلد_تري_نوديس": "mptt.managers.TreeManager.build_tree_nodes",
    "مبت_ماناجيرس_تري_ماناجير_تأخير_مبت_وبداتيس": "mptt.managers.TreeManager.delay_mptt_updates",
    "مبت_ماناجيرس_تري_ماناجير_جلب_كويريسيت": "mptt.managers.TreeManager.get_queryset",
    "مبت_ماناجيرس_تري_ماناجير_جلب_كويريسيت_انسيستورس": "mptt.managers.TreeManager.get_queryset_ancestors",
    "مبت_ماناجيرس_تري_ماناجير_جلب_كويريسيت_ديسيندانتس": "mptt.managers.TreeManager.get_queryset_descendants",
    "مبت_ماناجيرس_تري_ماناجير_ديسابل_مبت_وبداتيس": "mptt.managers.TreeManager.disable_mptt_updates",
    "مبت_ماناجيرس_تري_ماناجير_روت_نود": "mptt.managers.TreeManager.root_node",
    "مبت_ماناجيرس_تري_ماناجير_روت_نوديس": "mptt.managers.TreeManager.root_nodes",
    "مبت_ماناجيرس_تري_ماناجير_ريبويلد": "mptt.managers.TreeManager.rebuild",
    "مبت_ماناجيرس_تري_ماناجير_كونتريبوت_إلى_كلاس": "mptt.managers.TreeManager.contribute_to_class",
    "مبت_ماناجيرس_تري_ماناجير_موف_نود": "mptt.managers.TreeManager.move_node",
    "مبت_ماناجيرس_ديليجات_ماناجير": "mptt.managers.delegate_manager",
    "مبت_ماناجيرس_ونفيلتيريد_ماناجير": "mptt.managers.unfiltered_manager",
    "مبت_وتيلس_بريفياوس_كورينت_التالي": "mptt.utils.previous_current_next",
    "مبت_وتيلس_برينت_ديبوج_معلومات": "mptt.utils.print_debug_info",
    "مبت_وتيلس_تري_عنصر_مكرر": "mptt.utils.tree_item_iterator",
    "مبت_وتيلس_جلب_مخزّن_تريس": "mptt.utils.get_cached_trees",
    "مبت_وتيلس_دريلدون_تري_فور_نود": "mptt.utils.drilldown_tree_for_node",
    "مبت_يكسيبتيونس_كانت_ديسابل_وبداتيس": "mptt.exceptions.CantDisableUpdates",
    "مبت_يكسيبتيونس_ينفاليد_موف": "mptt.exceptions.InvalidMove",
}

DJANGO_MPTT_CONSTS = {
}

IMPORT_MODULES = ['mptt', 'mptt.apps', 'mptt.compat', 'mptt.exceptions', 'mptt.managers', 'mptt.querysets', 'mptt.templatetags.mptt_tags', 'mptt.utils']
IMPORT_CHECK = r"(?<![\w.])(?:mptt)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DJANGO_MPTT_HELP = [
    "# django_mptt - مكتبة mptt للغة APL",
]

_DJANGO_MPTT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _django_mptt_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DJANGO_MPTT_CONSTS:
        return DJANGO_MPTT_CONSTS[word]
    if word in DJANGO_MPTT_FUNCS:
        return DJANGO_MPTT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DJANGO_MPTT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DJANGO_MPTT_TOKEN.sub(_django_mptt_replace, text)
