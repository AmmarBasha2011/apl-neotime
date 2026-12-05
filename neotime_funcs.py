"""مولّد تلقائياً — مكتبة neotime لـ APL.

مكتبة neotime للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية neotime، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

NEOTIME_FUNCS = {
    "نيوتيم_اريثميتيك_راوند_هالف_إلى_يفين": "neotime.arithmetic.round_half_to_even",
    "نيوتيم_اريثميتيك_سيجنوم": "neotime.arithmetic.signum",
    "نيوتيم_اريثميتيك_متماثل_ديفمود": "neotime.arithmetic.symmetric_divmod",
    "نيوتيم_اريثميتيك_نانو_أضف": "neotime.arithmetic.nano_add",
    "نيوتيم_اريثميتيك_نانو_ديف": "neotime.arithmetic.nano_div",
    "نيوتيم_اريثميتيك_نانو_ديفمود": "neotime.arithmetic.nano_divmod",
    "نيوتيم_اريثميتيك_نانو_سوب": "neotime.arithmetic.nano_sub",
    "نيوتيم_اريثميتيك_نانو_مود": "neotime.arithmetic.nano_mod",
    "نيوتيم_اريثميتيك_نانو_مول": "neotime.arithmetic.nano_mul",
    "نيوتيم_تاريخ": "neotime.Date",
    "نيوتيم_تاريخ_أيام_ين_سنة": "neotime.Date.days_in_year",
    "نيوتيم_تاريخ_أيام_ين_شهر": "neotime.Date.days_in_month",
    "نيوتيم_تاريخ_إلى_ترتيبي": "neotime.Date.to_ordinal",
    "نيوتيم_تاريخ_إلى_كلوك_وقت": "neotime.Date.to_clock_time",
    "نيوتيم_تاريخ_إلى_ناتيف": "neotime.Date.to_native",
    "نيوتيم_تاريخ_بارس": "neotime.Date.parse",
    "نيوتيم_تاريخ_تودي": "neotime.Date.today",
    "نيوتيم_تاريخ_ريبلاك": "neotime.Date.replace",
    "نيوتيم_تاريخ_فروم_ترتيبي": "neotime.Date.from_ordinal",
    "نيوتيم_تاريخ_فروم_تيميستامب": "neotime.Date.from_timestamp",
    "نيوتيم_تاريخ_فروم_كلوك_وقت": "neotime.Date.from_clock_time",
    "نيوتيم_تاريخ_فروم_ناتيف": "neotime.Date.from_native",
    "نيوتيم_تاريخ_فروم_يسو_فورمات": "neotime.Date.from_iso_format",
    "نيوتيم_تاريخ_هل_ليب_سنة": "neotime.Date.is_leap_year",
    "نيوتيم_تاريخ_وتك_تودي": "neotime.Date.utc_today",
    "نيوتيم_تاريخ_وتك_فروم_تيميستامب": "neotime.Date.utc_from_timestamp",
    "نيوتيم_تاريخ_وقت_صف": "neotime.Date.time_tuple",
    "نيوتيم_تاريخ_ووقت": "neotime.DateTime",
    "نيوتيم_تاريخ_ووقت_إلى_ترتيبي": "neotime.DateTime.to_ordinal",
    "نيوتيم_تاريخ_ووقت_إلى_كلوك_وقت": "neotime.DateTime.to_clock_time",
    "نيوتيم_تاريخ_ووقت_إلى_ناتيف": "neotime.DateTime.to_native",
    "نيوتيم_تاريخ_ووقت_اس_تيميزون": "neotime.DateTime.as_timezone",
    "نيوتيم_تاريخ_ووقت_بارس": "neotime.DateTime.parse",
    "نيوتيم_تاريخ_ووقت_تاريخ": "neotime.DateTime.date",
    "نيوتيم_تاريخ_ووقت_تزنام": "neotime.DateTime.tzname",
    "نيوتيم_تاريخ_ووقت_تيميتز": "neotime.DateTime.timetz",
    "نيوتيم_تاريخ_ووقت_دست": "neotime.DateTime.dst",
    "نيوتيم_تاريخ_ووقت_ريبلاك": "neotime.DateTime.replace",
    "نيوتيم_تاريخ_ووقت_فروم_ترتيبي": "neotime.DateTime.from_ordinal",
    "نيوتيم_تاريخ_ووقت_فروم_تيميستامب": "neotime.DateTime.from_timestamp",
    "نيوتيم_تاريخ_ووقت_فروم_كلوك_وقت": "neotime.DateTime.from_clock_time",
    "نيوتيم_تاريخ_ووقت_فروم_ناتيف": "neotime.DateTime.from_native",
    "نيوتيم_تاريخ_ووقت_فروم_يسو_فورمات": "neotime.DateTime.from_iso_format",
    "نيوتيم_تاريخ_ووقت_كومبين": "neotime.DateTime.combine",
    "نيوتيم_تاريخ_ووقت_نو": "neotime.DateTime.now",
    "نيوتيم_تاريخ_ووقت_وتك_فروم_تيميستامب": "neotime.DateTime.utc_from_timestamp",
    "نيوتيم_تاريخ_ووقت_وتك_نو": "neotime.DateTime.utc_now",
    "نيوتيم_تاريخ_ووقت_وتك_وفسيت": "neotime.DateTime.utc_offset",
    "نيوتيم_تاريخ_ووقت_وتك_وقت_صف": "neotime.DateTime.utc_time_tuple",
    "نيوتيم_تاريخ_ووقت_وقت": "neotime.DateTime.time",
    "نيوتيم_تاريخ_ووقت_وقت_صف": "neotime.DateTime.time_tuple",
    "نيوتيم_تاريخ_ووقت_ويكدي": "neotime.DateTime.weekday",
    "نيوتيم_تاريخ_ووقت_يسو_فورمات": "neotime.DateTime.iso_format",
    "نيوتيم_تاريخ_ووقت_يسو_كاليندار": "neotime.DateTime.iso_calendar",
    "نيوتيم_تاريخ_ووقت_يسو_ويكدي": "neotime.DateTime.iso_weekday",
    "نيوتيم_تاريخ_ويكدي": "neotime.Date.weekday",
    "نيوتيم_تاريخ_يسو_فورمات": "neotime.Date.iso_format",
    "نيوتيم_تاريخ_يسو_كاليندار": "neotime.Date.iso_calendar",
    "نيوتيم_تاريخ_يسو_ويكدي": "neotime.Date.iso_weekday",
    "نيوتيم_دوراتيون": "neotime.Duration",
    "نيوتيم_دوراتيون_فروم_يسو_فورمات": "neotime.Duration.from_iso_format",
    "نيوتيم_دوراتيون_فروميسوفورمات": "neotime.Duration.fromisoformat",
    "نيوتيم_دوراتيون_يسو_فورمات": "neotime.Duration.iso_format",
    "نيوتيم_كلوك": "neotime.Clock",
    "نيوتيم_كلوك_افيلابل": "neotime.Clock.available",
    "نيوتيم_كلوك_بريسيسيون": "neotime.Clock.precision",
    "نيوتيم_كلوك_لوكال_وفسيت": "neotime.Clock.local_offset",
    "نيوتيم_كلوك_لوكال_وقت": "neotime.Clock.local_time",
    "نيوتيم_كلوك_وتك_وقت": "neotime.Clock.utc_time",
    "نيوتيم_كلوك_وقت": "neotime.ClockTime",
    "نيوتيم_كلوك_يمبليمينتاتيونس_PEP_564_كلوك": "neotime.clock_implementations.PEP564Clock",
    "نيوتيم_كلوك_يمبليمينتاتيونس_PEP_564_كلوك_افيلابل": "neotime.clock_implementations.PEP564Clock.available",
    "نيوتيم_كلوك_يمبليمينتاتيونس_PEP_564_كلوك_بريسيسيون": "neotime.clock_implementations.PEP564Clock.precision",
    "نيوتيم_كلوك_يمبليمينتاتيونس_PEP_564_كلوك_وتك_وقت": "neotime.clock_implementations.PEP564Clock.utc_time",
    "نيوتيم_كلوك_يمبليمينتاتيونس_ساف_كلوك": "neotime.clock_implementations.SafeClock",
    "نيوتيم_كلوك_يمبليمينتاتيونس_ساف_كلوك_افيلابل": "neotime.clock_implementations.SafeClock.available",
    "نيوتيم_كلوك_يمبليمينتاتيونس_ساف_كلوك_بريسيسيون": "neotime.clock_implementations.SafeClock.precision",
    "نيوتيم_كلوك_يمبليمينتاتيونس_ساف_كلوك_وتك_وقت": "neotime.clock_implementations.SafeClock.utc_time",
    "نيوتيم_كلوك_يمبليمينتاتيونس_ليب_C_كلوك": "neotime.clock_implementations.LibCClock",
    "نيوتيم_كلوك_يمبليمينتاتيونس_ليب_C_كلوك_افيلابل": "neotime.clock_implementations.LibCClock.available",
    "نيوتيم_كلوك_يمبليمينتاتيونس_ليب_C_كلوك_بريسيسيون": "neotime.clock_implementations.LibCClock.precision",
    "نيوتيم_كلوك_يمبليمينتاتيونس_ليب_C_كلوك_وتك_وقت": "neotime.clock_implementations.LibCClock.utc_time",
    "نيوتيم_ميتاكلاسيس_تاريخ_نوع": "neotime.metaclasses.DateType",
    "نيوتيم_ميتاكلاسيس_تاريخ_وقت_نوع": "neotime.metaclasses.DateTimeType",
    "نيوتيم_ميتاكلاسيس_وقت_نوع": "neotime.metaclasses.TimeType",
    "نيوتيم_وقت": "neotime.Time",
    "نيوتيم_وقت_إلى_كلوك_وقت": "neotime.Time.to_clock_time",
    "نيوتيم_وقت_إلى_ناتيف": "neotime.Time.to_native",
    "نيوتيم_وقت_تزنام": "neotime.Time.tzname",
    "نيوتيم_وقت_دست": "neotime.Time.dst",
    "نيوتيم_وقت_ريبلاك": "neotime.Time.replace",
    "نيوتيم_وقت_فروم_تيكس": "neotime.Time.from_ticks",
    "نيوتيم_وقت_فروم_كلوك_وقت": "neotime.Time.from_clock_time",
    "نيوتيم_وقت_فروم_ناتيف": "neotime.Time.from_native",
    "نيوتيم_وقت_فروم_يسو_فورمات": "neotime.Time.from_iso_format",
    "نيوتيم_وقت_نو": "neotime.Time.now",
    "نيوتيم_وقت_وتك_نو": "neotime.Time.utc_now",
    "نيوتيم_وقت_وتك_وفسيت": "neotime.Time.utc_offset",
    "نيوتيم_وقت_يسو_فورمات": "neotime.Time.iso_format",
}

NEOTIME_CONSTS = {
    "نيوتيم_MAX_INT64": "neotime.MAX_INT64",
    "نيوتيم_MAX_YEAR": "neotime.MAX_YEAR",
    "نيوتيم_MIN_INT64": "neotime.MIN_INT64",
    "نيوتيم_MIN_YEAR": "neotime.MIN_YEAR",
}

IMPORT_MODULES = ['neotime', 'neotime.arithmetic', 'neotime.clock_implementations', 'neotime.metaclasses']
IMPORT_CHECK = r"(?<![\w.])(?:neotime)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

NEOTIME_HELP = [
    "# neotime - مكتبة neotime للغة APL",
]

_NEOTIME_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _neotime_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in NEOTIME_CONSTS:
        return NEOTIME_CONSTS[word]
    if word in NEOTIME_FUNCS:
        return NEOTIME_FUNCS[word] + (open_paren or "")
    return match.group(0)


def NEOTIME_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _NEOTIME_TOKEN.sub(_neotime_replace, text)
