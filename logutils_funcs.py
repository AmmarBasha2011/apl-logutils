"""مولّد تلقائياً — مكتبة logutils لـ APL.

مكتبة logutils للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية logutils، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LOGUTILS_FUNCS = {
    "لوجوتيلس_ادابتير_لوجير_ادابتير": "logutils.adapter.LoggerAdapter",
    "لوجوتيلس_ادابتير_لوجير_ادابتير_استثناء": "logutils.adapter.LoggerAdapter.exception",
    "لوجوتيلس_ادابتير_لوجير_ادابتير_بروسيس": "logutils.adapter.LoggerAdapter.process",
    "لوجوتيلس_ادابتير_لوجير_ادابتير_جلب_يفيكتيف_ليفيل": "logutils.adapter.LoggerAdapter.getEffectiveLevel",
    "لوجوتيلس_ادابتير_لوجير_ادابتير_خطأ": "logutils.adapter.LoggerAdapter.error",
    "لوجوتيلس_ادابتير_لوجير_ادابتير_ديبوج": "logutils.adapter.LoggerAdapter.debug",
    "لوجوتيلس_ادابتير_لوجير_ادابتير_سجل": "logutils.adapter.LoggerAdapter.log",
    "لوجوتيلس_ادابتير_لوجير_ادابتير_ضبط_ليفيل": "logutils.adapter.LoggerAdapter.setLevel",
    "لوجوتيلس_ادابتير_لوجير_ادابتير_كريتيكال": "logutils.adapter.LoggerAdapter.critical",
    "لوجوتيلس_ادابتير_لوجير_ادابتير_معلومات": "logutils.adapter.LoggerAdapter.info",
    "لوجوتيلس_ادابتير_لوجير_ادابتير_هل_ينابليد_فور": "logutils.adapter.LoggerAdapter.isEnabledFor",
    "لوجوتيلس_ادابتير_لوجير_ادابتير_وارن": "logutils.adapter.LoggerAdapter.warn",
    "لوجوتيلس_ادابتير_لوجير_ادابتير_وارنينج": "logutils.adapter.LoggerAdapter.warning",
    "لوجوتيلس_ادابتير_لوجير_ادابتير_يملك_هاندليرس": "logutils.adapter.LoggerAdapter.hasHandlers",
    "لوجوتيلس_براك_ميساج": "logutils.BraceMessage",
    "لوجوتيلس_بيرسينت_ستيل": "logutils.PercentStyle",
    "لوجوتيلس_بيرسينت_ستيل_فورمات": "logutils.PercentStyle.format",
    "لوجوتيلس_بيرسينت_ستيل_وسيس_وقت": "logutils.PercentStyle.usesTime",
    "لوجوتيلس_دولار_ميساج": "logutils.DollarMessage",
    "لوجوتيلس_ديكتكونفيج_أساس_كونفيجوراتور": "logutils.dictconfig.BaseConfigurator",
    "لوجوتيلس_ديكتكونفيج_أساس_كونفيجوراتور_اس_صف": "logutils.dictconfig.BaseConfigurator.as_tuple",
    "لوجوتيلس_ديكتكونفيج_أساس_كونفيجوراتور_ريسولف": "logutils.dictconfig.BaseConfigurator.resolve",
    "لوجوتيلس_ديكتكونفيج_أساس_كونفيجوراتور_كفج_كونفيرت": "logutils.dictconfig.BaseConfigurator.cfg_convert",
    "لوجوتيلس_ديكتكونفيج_أساس_كونفيجوراتور_كونفيجور_كوستوم": "logutils.dictconfig.BaseConfigurator.configure_custom",
    "لوجوتيلس_ديكتكونفيج_أساس_كونفيجوراتور_كونفيرت": "logutils.dictconfig.BaseConfigurator.convert",
    "لوجوتيلس_ديكتكونفيج_أساس_كونفيجوراتور_يكست_كونفيرت": "logutils.dictconfig.BaseConfigurator.ext_convert",
    "لوجوتيلس_ديكتكونفيج_أساس_كونفيجوراتور_يمبورتير": "logutils.dictconfig.BaseConfigurator.importer",
    "لوجوتيلس_ديكتكونفيج_فاليد_يدينت": "logutils.dictconfig.valid_ident",
    "لوجوتيلس_ديكتكونفيج_قاموس_إعداد": "logutils.dictconfig.dictConfig",
    "لوجوتيلس_ديكتكونفيج_قاموس_كونفيجوراتور": "logutils.dictconfig.DictConfigurator",
    "لوجوتيلس_ديكتكونفيج_قاموس_كونفيجوراتور_أضف_فيلتيرس": "logutils.dictconfig.DictConfigurator.add_filters",
    "لوجوتيلس_ديكتكونفيج_قاموس_كونفيجوراتور_أضف_هاندليرس": "logutils.dictconfig.DictConfigurator.add_handlers",
    "لوجوتيلس_ديكتكونفيج_قاموس_كونفيجوراتور_كومون_لوجير_إعداد": "logutils.dictconfig.DictConfigurator.common_logger_config",
    "لوجوتيلس_ديكتكونفيج_قاموس_كونفيجوراتور_كونفيجور": "logutils.dictconfig.DictConfigurator.configure",
    "لوجوتيلس_ديكتكونفيج_قاموس_كونفيجوراتور_كونفيجور_روت": "logutils.dictconfig.DictConfigurator.configure_root",
    "لوجوتيلس_ديكتكونفيج_قاموس_كونفيجوراتور_كونفيجور_صفّي": "logutils.dictconfig.DictConfigurator.configure_filter",
    "لوجوتيلس_ديكتكونفيج_قاموس_كونفيجوراتور_كونفيجور_فورماتير": "logutils.dictconfig.DictConfigurator.configure_formatter",
    "لوجوتيلس_ديكتكونفيج_قاموس_كونفيجوراتور_كونفيجور_لوجير": "logutils.dictconfig.DictConfigurator.configure_logger",
    "لوجوتيلس_ديكتكونفيج_قاموس_كونفيجوراتور_كونفيجور_هاندلير": "logutils.dictconfig.DictConfigurator.configure_handler",
    "لوجوتيلس_ديكتكونفيج_كونفيرتينج_صف": "logutils.dictconfig.ConvertingTuple",
    "لوجوتيلس_ديكتكونفيج_كونفيرتينج_قائمة": "logutils.dictconfig.ConvertingList",
    "لوجوتيلس_ديكتكونفيج_كونفيرتينج_قائمة_اسحب": "logutils.dictconfig.ConvertingList.pop",
    "لوجوتيلس_ديكتكونفيج_كونفيرتينج_قاموس": "logutils.dictconfig.ConvertingDict",
    "لوجوتيلس_ديكتكونفيج_كونفيرتينج_قاموس_اسحب": "logutils.dictconfig.ConvertingDict.pop",
    "لوجوتيلس_ديكتكونفيج_كونفيرتينج_قاموس_جلب": "logutils.dictconfig.ConvertingDict.get",
    "لوجوتيلس_ديكتكونفيج_ناميد_هاندليرس_سوبورتيد": "logutils.dictconfig.named_handlers_supported",
    "لوجوتيلس_ريديس_ريديس_كويوي_ليستينير": "logutils.redis.RedisQueueListener",
    "لوجوتيلس_ريديس_ريديس_كويوي_ليستينير_ديكويوي": "logutils.redis.RedisQueueListener.dequeue",
    "لوجوتيلس_ريديس_ريديس_كويوي_ليستينير_ينكويوي_سينتينيل": "logutils.redis.RedisQueueListener.enqueue_sentinel",
    "لوجوتيلس_ريديس_ريديس_كويوي_هاندلير": "logutils.redis.RedisQueueHandler",
    "لوجوتيلس_ريديس_ريديس_كويوي_هاندلير_ينكويوي": "logutils.redis.RedisQueueHandler.enqueue",
    "لوجوتيلس_فورماتير": "logutils.Formatter",
    "لوجوتيلس_فورماتير_فورمات": "logutils.Formatter.format",
    "لوجوتيلس_فورماتير_فورمات_ميساج": "logutils.Formatter.formatMessage",
    "لوجوتيلس_فورماتير_وسيس_وقت": "logutils.Formatter.usesTime",
    "لوجوتيلس_كولوريز_كولوريزينج_تدفق_هاندلير": "logutils.colorize.ColorizingStreamHandler",
    "لوجوتيلس_كولوريز_كولوريزينج_تدفق_هاندلير_اوتبوت_كولوريزيد": "logutils.colorize.ColorizingStreamHandler.output_colorized",
    "لوجوتيلس_كولوريز_كولوريزينج_تدفق_هاندلير_فورمات": "logutils.colorize.ColorizingStreamHandler.format",
    "لوجوتيلس_كولوريز_كولوريزينج_تدفق_هاندلير_كولوريز": "logutils.colorize.ColorizingStreamHandler.colorize",
    "لوجوتيلس_كولوريز_كولوريزينج_تدفق_هاندلير_يميت": "logutils.colorize.ColorizingStreamHandler.emit",
    "لوجوتيلس_كويوي_كويوي_ليستينير": "logutils.queue.QueueListener",
    "لوجوتيلس_كويوي_كويوي_ليستينير_إيقاف": "logutils.queue.QueueListener.stop",
    "لوجوتيلس_كويوي_كويوي_ليستينير_بدء": "logutils.queue.QueueListener.start",
    "لوجوتيلس_كويوي_كويوي_ليستينير_بريبار": "logutils.queue.QueueListener.prepare",
    "لوجوتيلس_كويوي_كويوي_ليستينير_ديكويوي": "logutils.queue.QueueListener.dequeue",
    "لوجوتيلس_كويوي_كويوي_ليستينير_هاندل": "logutils.queue.QueueListener.handle",
    "لوجوتيلس_كويوي_كويوي_ليستينير_ينكويوي_سينتينيل": "logutils.queue.QueueListener.enqueue_sentinel",
    "لوجوتيلس_كويوي_كويوي_هاندلير": "logutils.queue.QueueHandler",
    "لوجوتيلس_كويوي_كويوي_هاندلير_بريبار": "logutils.queue.QueueHandler.prepare",
    "لوجوتيلس_كويوي_كويوي_هاندلير_يميت": "logutils.queue.QueueHandler.emit",
    "لوجوتيلس_كويوي_كويوي_هاندلير_ينكويوي": "logutils.queue.QueueHandler.enqueue",
    "لوجوتيلس_نص_تيمبلات_ستيل": "logutils.StringTemplateStyle",
    "لوجوتيلس_نص_تيمبلات_ستيل_فورمات": "logutils.StringTemplateStyle.format",
    "لوجوتيلس_نص_تيمبلات_ستيل_وسيس_وقت": "logutils.StringTemplateStyle.usesTime",
    "لوجوتيلس_نص_فورمات_ستيل": "logutils.StrFormatStyle",
    "لوجوتيلس_نص_فورمات_ستيل_فورمات": "logutils.StrFormatStyle.format",
    "لوجوتيلس_نول_هاندلير": "logutils.NullHandler",
    "لوجوتيلس_نول_هاندلير_إنشاء_قفل": "logutils.NullHandler.createLock",
    "لوجوتيلس_نول_هاندلير_هاندل": "logutils.NullHandler.handle",
    "لوجوتيلس_نول_هاندلير_يميت": "logutils.NullHandler.emit",
    "لوجوتيلس_هتب_HTTP_هاندلير": "logutils.http.HTTPHandler",
    "لوجوتيلس_هتب_HTTP_هاندلير_طبّق_سجل_ريكورد": "logutils.http.HTTPHandler.mapLogRecord",
    "لوجوتيلس_هتب_HTTP_هاندلير_يميت": "logutils.http.HTTPHandler.emit",
    "لوجوتيلس_يملك_هاندليرس": "logutils.hasHandlers",
}

LOGUTILS_CONSTS = {
}

IMPORT_MODULES = ['logutils', 'logutils.adapter', 'logutils.colorize', 'logutils.dictconfig', 'logutils.http', 'logutils.queue', 'logutils.redis']
IMPORT_CHECK = r"(?<![\w.])(?:logutils)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LOGUTILS_HELP = [
    "# logutils - مكتبة logutils للغة APL",
]

_LOGUTILS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _logutils_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LOGUTILS_CONSTS:
        return LOGUTILS_CONSTS[word]
    if word in LOGUTILS_FUNCS:
        return LOGUTILS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LOGUTILS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LOGUTILS_TOKEN.sub(_logutils_replace, text)
