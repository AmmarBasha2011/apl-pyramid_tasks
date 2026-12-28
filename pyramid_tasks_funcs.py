"""مولّد تلقائياً — مكتبة pyramid_tasks لـ APL.

مكتبة pyramid_tasks للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pyramid_tasks، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYRAMID_TASKS_FUNCS = {
    "مكتبة_أضف_بيريوديك_تاسك": "pyramid_tasks.add_periodic_task",
    "مكتبة_تاسك": "pyramid_tasks.task",
    "مكتبة_تاسكديريفيرس_أضف_تاسك_ديريفير": "pyramid_tasks.taskderivers.add_task_deriver",
    "مكتبة_تاسكديريفيرس_ابلي_تاسك_ديريفيرس": "pyramid_tasks.taskderivers.apply_task_derivers",
    "مكتبة_تاسكديريفيرس_تاسك_ديريفير_معلومات": "pyramid_tasks.taskderivers.TaskDeriverInfo",
    "مكتبة_تاسكديريفيرس_ينكلوديم": "pyramid_tasks.taskderivers.includeme",
    "مكتبة_ترانساكتيون_ينكلوديم": "pyramid_tasks.transaction.includeme",
    "مكتبة_جلب_تاسك_نتيجة": "pyramid_tasks.get_task_result",
    "مكتبة_ديفير_تاسك": "pyramid_tasks.defer_task",
    "مكتبة_ديفير_تاسك_ويث_خيارات": "pyramid_tasks.defer_task_with_options",
    "مكتبة_ريجيستير_تاسك": "pyramid_tasks.register_task",
    "مكتبة_سيتينجس_يكستراكت_سيليري_سيتينجس": "pyramid_tasks.settings.extract_celery_settings",
    "مكتبة_سيليري_أضف_بريلود_ارجومينتس": "pyramid_tasks.celery.add_preload_arguments",
    "مكتبة_سيليري_عند_بريلود_بارسيد": "pyramid_tasks.celery.on_preload_parsed",
    "مكتبة_ضبط_جلوبال_اب": "pyramid_tasks.set_global_app",
    "مكتبة_كورينت_تاسك": "pyramid_tasks.current_task",
    "مكتبة_كونتريب_بيراميد_تم_ترانساكتيون_تاسك_ديريفير": "pyramid_tasks.contrib.pyramid_tm.transaction_task_deriver",
    "مكتبة_كونتريب_بيراميد_تم_ينكلوديم": "pyramid_tasks.contrib.pyramid_tm.includeme",
    "مكتبة_ماك_سيليري_اب": "pyramid_tasks.make_celery_app",
    "مكتبة_يفينتس_سيليري_وركير_بروسيس_ينيت": "pyramid_tasks.events.CeleryWorkerProcessInit",
    "مكتبة_يفينتس_قبل_ديفير_تاسك": "pyramid_tasks.events.BeforeDeferTask",
    "مكتبة_ينكلوديم": "pyramid_tasks.includeme",
}

PYRAMID_TASKS_CONSTS = {
    "مكتبة_تاسكديريفيرس_فاسي0_إعداد": "pyramid_tasks.taskderivers.PHASE0_CONFIG",
    "مكتبة_فاسي1_إعداد": "pyramid_tasks.PHASE1_CONFIG",
    "مكتبة_فاسي2_إعداد": "pyramid_tasks.PHASE2_CONFIG",
    "مكتبة_فاسي3_إعداد": "pyramid_tasks.PHASE3_CONFIG",
}

IMPORT_MODULES = ['pyramid_tasks', 'pyramid_tasks.celery', 'pyramid_tasks.contrib.pyramid_tm', 'pyramid_tasks.events', 'pyramid_tasks.settings', 'pyramid_tasks.taskderivers', 'pyramid_tasks.transaction']
IMPORT_CHECK = r"(?<![\w.])(?:pyramid_tasks)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYRAMID_TASKS_HELP = [
    "# pyramid_tasks - مكتبة pyramid_tasks للغة APL",
]

_PYRAMID_TASKS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyramid_tasks_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYRAMID_TASKS_CONSTS:
        return PYRAMID_TASKS_CONSTS[word]
    if word in PYRAMID_TASKS_FUNCS:
        return PYRAMID_TASKS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYRAMID_TASKS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYRAMID_TASKS_TOKEN.sub(_pyramid_tasks_replace, text)
