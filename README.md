Last updated: 2026-12-04

# مكتبة django_mptt للغة APL

مكتبة mptt للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `mptt`.

## التثبيت

```
عمار مكتبة تحميل django_mptt
```

أو من داخل مشروعك:

```apl
استورد mptt
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `mptt`، فلازم تكون متسطبة:

```
pip install django-mptt
```

## الكلمات اللي بتضيفها

**46 عنصراً عربياً** (الدوال: 46، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `مبت_ابس_مبت_إعداد` | `mptt.apps.MpttConfig` | دالة |
| `مبت_الريدي_ريجيستيريد` | `mptt.AlreadyRegistered` | دالة |
| `مبت_تيمبلاتيتاجس_مبت_تاجس_تري_مسار` | `mptt.templatetags.mptt_tags.tree_path` | دالة |
| `مبت_تيمبلاتيتاجس_مبت_تاجس_تري_معلومات` | `mptt.templatetags.mptt_tags.tree_info` | دالة |
| `مبت_تيمبلاتيتاجس_مبت_تاجس_دريلدون_تري_فور_نود_نود` | `mptt.templatetags.mptt_tags.DrilldownTreeForNodeNode` | دالة |
| `مبت_تيمبلاتيتاجس_مبت_تاجس_دريلدون_تري_فور_نود_نود_ريندير` | `mptt.templatetags.mptt_tags.DrilldownTreeForNodeNode.render` | دالة |
| `مبت_تيمبلاتيتاجس_مبت_تاجس_دو_دريلدون_تري_فور_نود` | `mptt.templatetags.mptt_tags.do_drilldown_tree_for_node` | دالة |
| `مبت_تيمبلاتيتاجس_مبت_تاجس_ذاكرة_مؤقتة_تري_تشيلدرين` | `mptt.templatetags.mptt_tags.cache_tree_children` | دالة |
| `مبت_تيمبلاتيتاجس_مبت_تاجس_ريكورس_تري_نود` | `mptt.templatetags.mptt_tags.RecurseTreeNode` | دالة |
| `مبت_تيمبلاتيتاجس_مبت_تاجس_ريكورس_تري_نود_ريندير` | `mptt.templatetags.mptt_tags.RecurseTreeNode.render` | دالة |
| `مبت_تيمبلاتيتاجس_مبت_تاجس_ريكورسيتري` | `mptt.templatetags.mptt_tags.recursetree` | دالة |
| `مبت_تيمبلاتيتاجس_مبت_تاجس_فول_تري_فور_موديل` | `mptt.templatetags.mptt_tags.full_tree_for_model` | دالة |
| `مبت_تيمبلاتيتاجس_مبت_تاجس_فول_تري_فور_موديل_نود` | `mptt.templatetags.mptt_tags.FullTreeForModelNode` | دالة |
| `مبت_تيمبلاتيتاجس_مبت_تاجس_فول_تري_فور_موديل_نود_ريندير` | `mptt.templatetags.mptt_tags.FullTreeForModelNode.render` | دالة |
| `مبت_ريجيستير` | `mptt.register` | دالة |
| `مبت_كومبات_مخزّن_فيلد_قيمة` | `mptt.compat.cached_field_value` | دالة |
| `مبت_كويريسيتس_تري_كويري_ضبط` | `mptt.querysets.TreeQuerySet` | دالة |
| `مبت_كويريسيتس_تري_كويري_ضبط_اس_ماناجير` | `mptt.querysets.TreeQuerySet.as_manager` | دالة |
| `مبت_كويريسيتس_تري_كويري_ضبط_جلب_انسيستورس` | `mptt.querysets.TreeQuerySet.get_ancestors` | دالة |
| `مبت_كويريسيتس_تري_كويري_ضبط_جلب_ديسيندانتس` | `mptt.querysets.TreeQuerySet.get_descendants` | دالة |
| `مبت_كويريسيتس_تري_كويري_ضبط_جلب_مخزّن_تريس` | `mptt.querysets.TreeQuerySet.get_cached_trees` | دالة |
| `مبت_ماناجيرس_SQ_عدد` | `mptt.managers.SQCount` | دالة |
| `مبت_ماناجيرس_تري_ماناجير` | `mptt.managers.TreeManager` | دالة |
| `مبت_ماناجيرس_تري_ماناجير_أدرج_نود` | `mptt.managers.TreeManager.insert_node` | دالة |
| `مبت_ماناجيرس_تري_ماناجير_أضف_ريلاتيد_عدد` | `mptt.managers.TreeManager.add_related_count` | دالة |
| `مبت_ماناجيرس_تري_ماناجير_بارتيال_ريبويلد` | `mptt.managers.TreeManager.partial_rebuild` | دالة |
| `مبت_ماناجيرس_تري_ماناجير_بويلد_تري_نوديس` | `mptt.managers.TreeManager.build_tree_nodes` | دالة |
| `مبت_ماناجيرس_تري_ماناجير_تأخير_مبت_وبداتيس` | `mptt.managers.TreeManager.delay_mptt_updates` | دالة |
| `مبت_ماناجيرس_تري_ماناجير_جلب_كويريسيت` | `mptt.managers.TreeManager.get_queryset` | دالة |
| `مبت_ماناجيرس_تري_ماناجير_جلب_كويريسيت_انسيستورس` | `mptt.managers.TreeManager.get_queryset_ancestors` | دالة |
| `مبت_ماناجيرس_تري_ماناجير_جلب_كويريسيت_ديسيندانتس` | `mptt.managers.TreeManager.get_queryset_descendants` | دالة |
| `مبت_ماناجيرس_تري_ماناجير_ديسابل_مبت_وبداتيس` | `mptt.managers.TreeManager.disable_mptt_updates` | دالة |
| `مبت_ماناجيرس_تري_ماناجير_روت_نود` | `mptt.managers.TreeManager.root_node` | دالة |
| `مبت_ماناجيرس_تري_ماناجير_روت_نوديس` | `mptt.managers.TreeManager.root_nodes` | دالة |
| `مبت_ماناجيرس_تري_ماناجير_ريبويلد` | `mptt.managers.TreeManager.rebuild` | دالة |
| `مبت_ماناجيرس_تري_ماناجير_كونتريبوت_إلى_كلاس` | `mptt.managers.TreeManager.contribute_to_class` | دالة |
| `مبت_ماناجيرس_تري_ماناجير_موف_نود` | `mptt.managers.TreeManager.move_node` | دالة |
| `مبت_ماناجيرس_ديليجات_ماناجير` | `mptt.managers.delegate_manager` | دالة |
| `مبت_ماناجيرس_ونفيلتيريد_ماناجير` | `mptt.managers.unfiltered_manager` | دالة |
| `مبت_وتيلس_بريفياوس_كورينت_التالي` | `mptt.utils.previous_current_next` | دالة |
| `مبت_وتيلس_برينت_ديبوج_معلومات` | `mptt.utils.print_debug_info` | دالة |
| `مبت_وتيلس_تري_عنصر_مكرر` | `mptt.utils.tree_item_iterator` | دالة |
| `مبت_وتيلس_جلب_مخزّن_تريس` | `mptt.utils.get_cached_trees` | دالة |
| `مبت_وتيلس_دريلدون_تري_فور_نود` | `mptt.utils.drilldown_tree_for_node` | دالة |
| `مبت_يكسيبتيونس_كانت_ديسابل_وبداتيس` | `mptt.exceptions.CantDisableUpdates` | دالة |
| `مبت_يكسيبتيونس_ينفاليد_موف` | `mptt.exceptions.InvalidMove` | دالة |
