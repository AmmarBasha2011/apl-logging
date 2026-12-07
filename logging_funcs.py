"""
APL - Logging Library
Full logging wrapper with Arabic keywords
"""

LOGGING_FUNCS = {
    # المسجلات
    "مسجل": "logging.getLogger",
    "مسجّل": "logging.getLogger",
    "أنشئ_مسجل": "logging.getLogger",
    "جذر_تسجيل": "logging.getLogger",
    "سجل_جذر": "logging.getLogger",
    "محول_سجل": "logging.LoggerAdapter",
    "سجل_إضافي": "logging.LoggerAdapter",

    # التكوين
    "أساسي": "logging.basicConfig",
    "تكوين_تسجيل": "logging.basicConfig",
    "سجل_أساسي": "logging.basicConfig",

    # التسجيل على المسجل الجذر
    "تسجيل": "logging.log",
    "تصحيح": "logging.debug",
    "معلومات": "logging.info",
    "تحذير": "logging.warning",
    "خطأ_تسجيل": "logging.error",
    "حرج": "logging.critical",
    "استثناء_سجل": "logging.exception",
    "استثناء_تسجيل": "logging.exception",

    # التنسيق والمعالجات والفلاتر
    "شكل": "logging.Formatter",
    "معالج": "logging.Handler",
    "معالج_ملف": "logging.FileHandler",
    "معالج_شاشة": "logging.StreamHandler",
    "دوار": "logging.handlers.RotatingFileHandler",
    "مؤقت_دوار": "logging.handlers.TimedRotatingFileHandler",
    "معالج_tcp": "logging.handlers.SocketHandler",
    "معالج_udp": "logging.handlers.DatagramHandler",
    "معالج_syslog": "logging.handlers.SysLogHandler",
    "معالج_nt": "logging.handlers.NTEventLogHandler",
    "معالج_http": "logging.handlers.HTTPHandler",
    "طابور_سجل": "logging.handlers.QueueHandler",
    "مستمع_سجل": "logging.handlers.QueueListener",

    # الإغلاق وأدوات عامة
    "أغلق": "logging.shutdown",
    "تنظيف": "logging.shutdown",
    "تحذيرات_مرة": "logging.captureWarnings",
}

# كلمات الوسائط المسمّاة، مش دوال: أساسي(صيغة="%(message)s")
# بايثون مافيهاش logging.fmt، فنداء صيغة() كان بيوصل لاسم مش موجود.
LOGGING_KWARGS = {
    "صيغة": "fmt",
    "تاريخ_صيغة": "datefmt",
}

LOGGING_VERBS = {
    "سجل_تصحيح": "logging.debug",
    "سجل_معلومات": "logging.info",
    "سجل_تحذير": "logging.warning",
    "سجل_خطأ": "logging.error",
    "سجل_حرج": "logging.critical",
    "سجل_استثناء": "logging.exception",
    "سجل_تهيئة": "logging.basicConfig",
}

LOGGING_PATTERN = r"(?<![\w.\u0600-\u06FF])(" + "|".join(sorted(LOGGING_FUNCS.keys(), key=len, reverse=True)) + r")\s*\("

# دوال الكائن بعد نقطة: سجل.ضع_مستوى(...) و سجل.تصحيح(...)
LOGGING_METHODS = {
    "مستوى": "setLevel",
    "ضع_مستوى": "setLevel",
    "ضع_شكل": "setFormatter",
    "أضف_معالج": "addHandler",
    "أزل_معالج": "removeHandler",
    "أضف_فلتر": "addFilter",
    "أزل_فلتر": "removeFilter",
    "مستوى_فعّال": "getEffectiveLevel",
    "تسجيل": "log",
    "تصحيح": "debug",
    "معلومات": "info",
    "تحذير": "warning",
    "خطأ_تسجيل": "error",
    "حرج": "critical",
    "استثناء_سجل": "exception",
}

LOGGING_METHOD_PATTERN = r"(?<=\.)(" + "|".join(sorted(LOGGING_METHODS.keys(), key=len, reverse=True)) + r")\s*\("

# خصائص بلا أقواس: سجل.اسم_المسجل
LOGGING_PROPS = {
    "اسم_المسجل": "name",
    "أب": "parent",
    "منتشر": "propagate",
    "مُعَطَّل": "disabled",
    "بيانات_إضافية": "extra",
}

LOGGING_PROP_PATTERN = r"(?<=\.)(" + "|".join(sorted(LOGGING_PROPS.keys(), key=len, reverse=True)) + r")(?![\w\u0600-\u06FF(])"


LOGGING_HELP = [
    "# === المسجلات ===",
    "مسجل(اسم)                      - logging.getLogger(اسم)",
    "جذر_تسجيل()                    - المسجل الجذر",
    "# === التكوين ===",
    "تكوين_تسجيل(level=مستوى_معلومات) - logging.basicConfig",
    "سجل.ضع_مستوى(مستوى_تصحيح)      - تعيين المستوى",
    "# === المستويات (بلا أقواس) ===",
    "مستوى_تصحيح / مستوى_معلومات / مستوى_تحذير / مستوى_خطأ / مستوى_حرج",
    "# === المعالجات ===",
    "معالج_ملف(ملف)                 - معالج ملف",
    "معالج_شاشة()                   - معالج شاشة",
    "دوار(ملف, maxBytes=..., backupCount=...) - ملف دوّار",
    "سجل.أضف_معالج(معالج) / سجل.أزل_معالج(معالج)",
    "# === التنسيق والفلاتر ===",
    "شكل(تنسيق)                     - منسق النصوص",
    "معالج.ضع_شكل(شكل)              - تعيين المنسق",
    "سجل.أضف_فلتر(فلتر) / سجل.أزل_فلتر(فلتر)",
    "# === التسجيل ===",
    "تصحيح(رسالة) / معلومات(رسالة) / تحذير(رسالة) / خطأ_تسجيل(رسالة) / حرج(رسالة)  - المسجل الجذر",
    "سجل.تصحيح(رسالة) / سجل.معلومات(رسالة) / ...  - مسجل محدد",
    "استثناء_سجل(رسالة)             - خطأ مع التتبع",
    "# === الخصائص (بلا أقواس) ===",
    "سجل.اسم_المسجل / سجل.أب / سجل.منتشر",
    "# === البيانات الإضافية ===",
    "محول_سجل(مسجل, بيانات)         - LoggerAdapter",
    "# === الإغلاق ===",
    "أغلق()                         - إغلاق كل المسجلات",
]

IMPORT_NAME = "logging"
IMPORT_CHECK = r"logging\."
IMPORT_STATEMENT = "import logging, logging.handlers"

# مستويات التسجيل كقيم ثابتة (تُستعمل وحدها بلا أقواس)
LOGGING_CONSTANTS = {
    "مستوى_تصحيح": "logging.DEBUG",
    "مستوى_معلومات": "logging.INFO",
    "مستوى_تحذير": "logging.WARNING",
    "مستوى_خطأ": "logging.ERROR",
    "مستوى_حرج": "logging.CRITICAL",
}

LOGGING_CONSTANT_PATTERN = (
    r"(?<![\w.\u0600-\u06FF])("
    + "|".join(sorted(LOGGING_CONSTANTS.keys(), key=len, reverse=True))
    + r")(?![\w\u0600-\u06FF])"
)
