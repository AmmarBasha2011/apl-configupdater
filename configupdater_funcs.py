"""مولّد تلقائياً — مكتبة configupdater لـ APL.

مكتبة configupdater للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية configupdater، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CONFIGUPDATER_FUNCS = {
    "كونفيجوبداتير_بارسير_بارسير": "configupdater.parser.Parser",
    "كونفيجوبداتير_بارسير_بارسير_اقرأ": "configupdater.parser.Parser.read",
    "كونفيجوبداتير_بارسير_بارسير_اقرأ_ملف": "configupdater.parser.Parser.read_file",
    "كونفيجوبداتير_بارسير_بارسير_اقرأ_نص": "configupdater.parser.Parser.read_string",
    "كونفيجوبداتير_بارسير_بارسير_وبتيونكسفورم": "configupdater.parser.Parser.optionxform",
    "كونفيجوبداتير_بارسير_ينكونسيستينت_حالة_خطأ": "configupdater.parser.InconsistentStateError",
    "كونفيجوبداتير_بلوك_اسيجن_مولتيلين_قيمة_خطأ": "configupdater.block.AssignMultilineValueError",
    "كونفيجوبداتير_بلوك_الريدي_اتاتشيد_خطأ": "configupdater.block.AlreadyAttachedError",
    "كونفيجوبداتير_بلوك_بلوك": "configupdater.block.Block",
    "كونفيجوبداتير_بلوك_بلوك_أضف_سطر": "configupdater.block.Block.add_line",
    "كونفيجوبداتير_بلوك_بلوك_اتاتش": "configupdater.block.Block.attach",
    "كونفيجوبداتير_بلوك_بلوك_ديتاتش": "configupdater.block.Block.detach",
    "كونفيجوبداتير_بلوك_بلوك_يملك_كونتينير": "configupdater.block.Block.has_container",
    "كونفيجوبداتير_بلوك_سباك": "configupdater.block.Space",
    "كونفيجوبداتير_بلوك_كومينت": "configupdater.block.Comment",
    "كونفيجوبداتير_بلوك_نوت_اتاتشيد_خطأ": "configupdater.block.NotAttachedError",
    "كونفيجوبداتير_بويلدير_بلوك_بويلدير": "configupdater.builder.BlockBuilder",
    "كونفيجوبداتير_بويلدير_بلوك_بويلدير_خيار": "configupdater.builder.BlockBuilder.option",
    "كونفيجوبداتير_بويلدير_بلوك_بويلدير_سباك": "configupdater.builder.BlockBuilder.space",
    "كونفيجوبداتير_بويلدير_بلوك_بويلدير_سيكتيون": "configupdater.builder.BlockBuilder.section",
    "كونفيجوبداتير_بويلدير_بلوك_بويلدير_كومينت": "configupdater.builder.BlockBuilder.comment",
    "كونفيجوبداتير_خيار_خيار": "configupdater.option.Option",
    "كونفيجوبداتير_خيار_خيار_أضف_سطر": "configupdater.option.Option.add_line",
    "كونفيجوبداتير_خيار_خيار_أضف_قيمة": "configupdater.option.Option.add_value",
    "كونفيجوبداتير_خيار_خيار_ألحق": "configupdater.option.Option.append",
    "كونفيجوبداتير_خيار_خيار_اس_قائمة": "configupdater.option.Option.as_list",
    "كونفيجوبداتير_خيار_خيار_ضبط_قيم": "configupdater.option.Option.set_values",
    "كونفيجوبداتير_خيار_خيار_قيمة_بدء_يدكس": "configupdater.option.Option.value_start_idx",
    "كونفيجوبداتير_خيار_لاشيء_قيمة_ديسالويد": "configupdater.option.NoneValueDisallowed",
    "كونفيجوبداتير_خيار_لاشيء_قيمة_ديسالويد_وارن": "configupdater.option.NoneValueDisallowed.warn",
    "كونفيجوبداتير_خيار_هل_مولتي_سطر": "configupdater.option.is_multi_line",
    "كونفيجوبداتير_دوكومينت_دوكومينت": "configupdater.document.Document",
    "كونفيجوبداتير_دوكومينت_دوكومينت_أضف_سيكتيون": "configupdater.document.Document.add_section",
    "كونفيجوبداتير_دوكومينت_دوكومينت_إلى_قاموس": "configupdater.document.Document.to_dict",
    "كونفيجوبداتير_دوكومينت_دوكومينت_احذف_خيار": "configupdater.document.Document.remove_option",
    "كونفيجوبداتير_دوكومينت_دوكومينت_احذف_سيكتيون": "configupdater.document.Document.remove_section",
    "كونفيجوبداتير_دوكومينت_دوكومينت_امسح": "configupdater.document.Document.clear",
    "كونفيجوبداتير_دوكومينت_دوكومينت_تكرار_سيكتيونس": "configupdater.document.Document.iter_sections",
    "كونفيجوبداتير_دوكومينت_دوكومينت_جلب": "configupdater.document.Document.get",
    "كونفيجوبداتير_دوكومينت_دوكومينت_جلب_سيكتيون": "configupdater.document.Document.get_section",
    "كونفيجوبداتير_دوكومينت_دوكومينت_خيارات": "configupdater.document.Document.options",
    "كونفيجوبداتير_دوكومينت_دوكومينت_سيكتيون_بلوكس": "configupdater.document.Document.section_blocks",
    "كونفيجوبداتير_دوكومينت_دوكومينت_سيكتيونس": "configupdater.document.Document.sections",
    "كونفيجوبداتير_دوكومينت_دوكومينت_ضبط": "configupdater.document.Document.set",
    "كونفيجوبداتير_دوكومينت_دوكومينت_عناصر": "configupdater.document.Document.items",
    "كونفيجوبداتير_دوكومينت_دوكومينت_فاليدات_فورمات": "configupdater.document.Document.validate_format",
    "كونفيجوبداتير_دوكومينت_دوكومينت_وبتيونكسفورم": "configupdater.document.Document.optionxform",
    "كونفيجوبداتير_دوكومينت_دوكومينت_يملك_خيار": "configupdater.document.Document.has_option",
    "كونفيجوبداتير_دوكومينت_دوكومينت_يملك_سيكتيون": "configupdater.document.Document.has_section",
    "كونفيجوبداتير_سيكتيون_سيكتيون": "configupdater.section.Section",
    "كونفيجوبداتير_سيكتيون_سيكتيون_أدرج_عند": "configupdater.section.Section.insert_at",
    "كونفيجوبداتير_سيكتيون_سيكتيون_أضف_خيار": "configupdater.section.Section.add_option",
    "كونفيجوبداتير_سيكتيون_سيكتيون_أضف_سباك": "configupdater.section.Section.add_space",
    "كونفيجوبداتير_سيكتيون_سيكتيون_أضف_كومينت": "configupdater.section.Section.add_comment",
    "كونفيجوبداتير_سيكتيون_سيكتيون_إلى_قاموس": "configupdater.section.Section.to_dict",
    "كونفيجوبداتير_سيكتيون_سيكتيون_إنشاء_خيار": "configupdater.section.Section.create_option",
    "كونفيجوبداتير_سيكتيون_سيكتيون_امسح": "configupdater.section.Section.clear",
    "كونفيجوبداتير_سيكتيون_سيكتيون_تكرار_خيارات": "configupdater.section.Section.iter_options",
    "كونفيجوبداتير_سيكتيون_سيكتيون_جلب": "configupdater.section.Section.get",
    "كونفيجوبداتير_سيكتيون_سيكتيون_خيار_بلوكس": "configupdater.section.Section.option_blocks",
    "كونفيجوبداتير_سيكتيون_سيكتيون_خيارات": "configupdater.section.Section.options",
    "كونفيجوبداتير_سيكتيون_سيكتيون_ضبط": "configupdater.section.Section.set",
    "كونفيجوبداتير_سيكتيون_سيكتيون_عناصر": "configupdater.section.Section.items",
    "كونفيجوبداتير_سيكتيون_سيكتيون_يملك_خيار": "configupdater.section.Section.has_option",
    "كونفيجوبداتير_كونتينير_كونتينير": "configupdater.container.Container",
    "كونفيجوبداتير_كونتينير_كونتينير_ألحق": "configupdater.container.Container.append",
    "كونفيجوبداتير_كونتينير_كونتينير_تكرار_بلوكس": "configupdater.container.Container.iter_blocks",
    "كونفيجوبداتير_كونفيجوبداتير_إعداد_وبداتير": "configupdater.configupdater.ConfigUpdater",
    "كونفيجوبداتير_كونفيجوبداتير_إعداد_وبداتير_اقرأ": "configupdater.configupdater.ConfigUpdater.read",
    "كونفيجوبداتير_كونفيجوبداتير_إعداد_وبداتير_اقرأ_ملف": "configupdater.configupdater.ConfigUpdater.read_file",
    "كونفيجوبداتير_كونفيجوبداتير_إعداد_وبداتير_اقرأ_نص": "configupdater.configupdater.ConfigUpdater.read_string",
    "كونفيجوبداتير_كونفيجوبداتير_إعداد_وبداتير_اكتب": "configupdater.configupdater.ConfigUpdater.write",
    "كونفيجوبداتير_كونفيجوبداتير_إعداد_وبداتير_حدّث_ملف": "configupdater.configupdater.ConfigUpdater.update_file",
    "كونفيجوبداتير_كونفيجوبداتير_إعداد_وبداتير_فاليدات_فورمات": "configupdater.configupdater.ConfigUpdater.validate_format",
    "كونفيجوبداتير_كونفيجوبداتير_نو_إعداد_ملف_اقرأ_خطأ": "configupdater.configupdater.NoConfigFileReadError",
}

CONFIGUPDATER_CONSTS = {
    "كونفيجوبداتير_بلوك_TYPE_تشيكينج": "configupdater.block.TYPE_CHECKING",
    "كونفيجوبداتير_بويلدير_TYPE_تشيكينج": "configupdater.builder.TYPE_CHECKING",
    "كونفيجوبداتير_خيار_TYPE_تشيكينج": "configupdater.option.TYPE_CHECKING",
    "كونفيجوبداتير_سيكتيون_TYPE_تشيكينج": "configupdater.section.TYPE_CHECKING",
    "كونفيجوبداتير_كونتينير_TYPE_تشيكينج": "configupdater.container.TYPE_CHECKING",
}

IMPORT_MODULES = ['configupdater', 'configupdater.block', 'configupdater.builder', 'configupdater.configupdater', 'configupdater.container', 'configupdater.document', 'configupdater.option', 'configupdater.parser', 'configupdater.section']
IMPORT_CHECK = r"(?<![\w.])(?:configupdater)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CONFIGUPDATER_HELP = [
    "# configupdater - مكتبة configupdater للغة APL",
]

_CONFIGUPDATER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _configupdater_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CONFIGUPDATER_CONSTS:
        return CONFIGUPDATER_CONSTS[word]
    if word in CONFIGUPDATER_FUNCS:
        return CONFIGUPDATER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CONFIGUPDATER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CONFIGUPDATER_TOKEN.sub(_configupdater_replace, text)
