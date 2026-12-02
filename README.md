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
| `مسجل` | `logging.getLogger` | دالة |
| `مسجّل` | `logging.getLogger` | دالة |
| `أنشئ_مسجل` | `logging.getLogger` | دالة |
| `جذر_تسجيل` | `logging.getLogger` | دالة |
| `سجل_جذر` | `logging.getLogger` | دالة |
| `محول_سجل` | `logging.LoggerAdapter` | دالة |
| `سجل_إضافي` | `logging.LoggerAdapter` | دالة |
| `أساسي` | `logging.basicConfig` | دالة |
| `تكوين_تسجيل` | `logging.basicConfig` | دالة |
| `سجل_أساسي` | `logging.basicConfig` | دالة |
| `تسجيل` | `logging.log` | دالة |
| `تصحيح` | `logging.debug` | دالة |
| `معلومات` | `logging.info` | دالة |
| `تحذير` | `logging.warning` | دالة |
| `خطأ_تسجيل` | `logging.error` | دالة |
| `حرج` | `logging.critical` | دالة |
| `استثناء_سجل` | `logging.exception` | دالة |
| `استثناء_تسجيل` | `logging.exception` | دالة |
| `شكل` | `logging.Formatter` | دالة |
| `معالج` | `logging.Handler` | دالة |
| `معالج_ملف` | `logging.FileHandler` | دالة |
| `معالج_شاشة` | `logging.StreamHandler` | دالة |
| `دوار` | `logging.handlers.RotatingFileHandler` | دالة |
| `مؤقت_دوار` | `logging.handlers.TimedRotatingFileHandler` | دالة |
| `معالج_tcp` | `logging.handlers.SocketHandler` | دالة |
| `معالج_udp` | `logging.handlers.DatagramHandler` | دالة |
| `معالج_syslog` | `logging.handlers.SysLogHandler` | دالة |
| `معالج_nt` | `logging.handlers.NTEventLogHandler` | دالة |
| `معالج_http` | `logging.handlers.HTTPHandler` | دالة |
| `طابور_سجل` | `logging.handlers.QueueHandler` | دالة |
| `مستمع_سجل` | `logging.handlers.QueueListener` | دالة |
| `أغلق` | `logging.shutdown` | دالة |
| `تنظيف` | `logging.shutdown` | دالة |
| `تحذيرات_مرة` | `logging.captureWarnings` | دالة |
| `مستوى` | `setLevel` | دالة |
| `ضع_مستوى` | `setLevel` | دالة |
| `ضع_شكل` | `setFormatter` | دالة |
| `أضف_معالج` | `addHandler` | دالة |
| `أزل_معالج` | `removeHandler` | دالة |
| `أضف_فلتر` | `addFilter` | دالة |
| `أزل_فلتر` | `removeFilter` | دالة |
| `مستوى_فعّال` | `getEffectiveLevel` | دالة |
| `اسم_المسجل` | `name` | خاصية |
| `أب` | `parent` | خاصية |
| `منتشر` | `propagate` | خاصية |
| `مُعَطَّل` | `disabled` | خاصية |
| `بيانات_إضافية` | `extra` | خاصية |
| `مستوى_تصحيح` | `logging.DEBUG` | ثابت |
| `مستوى_معلومات` | `logging.INFO` | ثابت |
| `مستوى_تحذير` | `logging.WARNING` | ثابت |
| `مستوى_خطأ` | `logging.ERROR` | ثابت |
| `مستوى_حرج` | `logging.CRITICAL` | ثابت |

## الملفات

- `apl-library.json` — إعدادات المكتبة اللي مدير الحزم بيقراها.
- `logging_funcs.py` — كود المكتبة.
- `LICENSE` — رخصة PSF-2.0 زي APL وبايثون.

## الرخصة

كود الربط والكلمات العربية هنا ملك APL ومترخّص PSF-2.0، زي APL وبايثون.

المكتبة بتستدعي وحدات من مكتبة Python القياسية، والحقوق هناك لمؤسسة Python وبرخصة PSF.
