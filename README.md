# مكتبة logging للغة APL

كلمات عربية إضافية للغة APL (logging).

## التثبيت

```
عمار مكتبة تحميل logging
```

أو من داخل مشروعك:

```apl
استورد logging
```

## الاستخدام

المكتبة مكتوبة بـ Python القياسي بس، مفيش أي حزمة خارجية.

## الكلمات اللي بتضيفها

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `مستوى` | `setLevel` | دالة |
| `ضع_مستوى` | `setLevel` | دالة |
| `شكل` | `logging.Formatter` | دالة |
| `ضع_شكل` | `handler.setFormatter` | دالة |
| `صيغة` | `fmt` | دالة |
| `تاريخ_صيغة` | `datefmt` | دالة |
| `معالج` | `logging.Handler` | دالة |
| `معالج_ملف` | `logging.FileHandler` | دالة |
| `أضف_معالج` | `logger.addHandler` | دالة |
| `أزل_معالج` | `logger.removeHandler` | دالة |
| `جذر_تسجيل` | `logging.root` | دالة |
| `سجل_جذر` | `logging.root` | دالة |
| `سجل_أساسي` | `logging` | دالة |
| `تسجيل` | `logging.log` | دالة |
| `تصحيح` | `debug` | دالة |
| `معلومات` | `info` | دالة |
| `تحذير` | `warning` | دالة |
| `خطأ_تسجيل` | `error` | دالة |
| `حرج` | `critical` | دالة |
| `استثناء_سجل` | `exception` | دالة |
| `أضف_فلتر` | `logger.addFilter` | دالة |
| `أزل_فلتر` | `logger.removeFilter` | دالة |
| `اسم_فلتر` | `filter.name` | دالة |
| `اسم_المسجل` | `logger.name` | دالة |
| `أب` | `logger.parent` | دالة |
| `منتشر` | `logger.propagate` | دالة |
| `مكّن` | `logger.disabled` | دالة |
| `فعّل` | `logger.enable` | دالة |
| `عطّل` | `logger.disable` | دالة |
| `مستوى_فعّال` | `logger.getEffectiveLevel` | دالة |
| `مُعَطَّل` | `logger.disabled` | دالة |
| `محول_سجل` | `logging.LoggerAdapter` | دالة |
| `بيانات_إضافية` | `logger.extra` | دالة |
| `أغلق` | `logging.shutdown` | دالة |
| `معالجات` | `logging.handlers` | دالة |
| `دوار` | `logging.handlers.RotatingFileHandler` | دالة |
| `مؤقت_دوار` | `logging.handlers.TimedRotatingFileHandler` | دالة |
| `معالج_tcp` | `logging.handlers.SocketHandler` | دالة |
| `معالج_udp` | `logging.handlers.DatagramHandler` | دالة |
| `معالج_syslog` | `logging.handlers.SysLogHandler` | دالة |
| `معجل_nt` | `logging.handlers.NTEventLogHandler` | دالة |
| `معالج_http` | `logging.handlers.HTTPHandler` | دالة |
| `طابور_سجل` | `logging.handlers.QueueHandler` | دالة |
| `مستمع_سجل` | `logging.handlers.QueueListener` | دالة |
| `قفل_سجل` | `logging._lock` | دالة |
| `تحذير_مرة` | `logging._warnings` | دالة |
| `تحذيرات_مرة` | `logging.captureWarnings` | دالة |
| `كتالوجات` | `logging.Logger.manager.loggerDict` | دالة |
| `كل_المسجلات` | `logging.Logger.manager` | دالة |
| `مستوى_تصحيح` | `logging.DEBUG` | ثابت |
| `مستوى_معلومات` | `logging.INFO` | ثابت |
| `مستوى_تحذير` | `logging.WARNING` | ثابت |
| `مستوى_خطأ` | `logging.ERROR` | ثابت |
| `مستوى_حرج` | `logging.CRITICAL` | ثابت |
| `أساسي` | `logging.basicConfig` | دالة |
| `أنشئ_مسجل` | `logging.getLogger` | دالة |
| `استثناء_تسجيل` | `logging.exception` | دالة |
| `تكوين_تسجيل` | `logging.basicConfig` | دالة |
| `تنظيف` | `logging.shutdown` | دالة |
| `سجل_إضافي` | `logging.LoggerAdapter` | دالة |
| `مسجل` | `logging.getLogger` | دالة |
| `مسجّل` | `logging.getLogger` | دالة |
| `معالج_شاشة` | `logging.StreamHandler` | دالة |

## الملفات

- `apl-library.json` — إعدادات المكتبة اللي مدير الحزم بيقراها.
- `logging_funcs.py` — كود المكتبة.
- `LICENSE` — رخصة PSF-2.0 زي APL وبايثون.

## الرخصة

كود الربط والكلمات العربية هنا ملك APL ومترخّص PSF-2.0، زي APL وبايثون.

المكتبة بتستدعي وحدات من مكتبة Python القياسية، والحقوق هناك لمؤسسة Python وبرخصة PSF.
