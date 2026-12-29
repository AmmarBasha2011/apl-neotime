Last updated: 2026-12-05

# مكتبة neotime للغة APL

مكتبة neotime للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `neotime`.

## التثبيت

```
عمار مكتبة تحميل neotime
```

أو من داخل مشروعك:

```apl
استورد neotime
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `neotime`، فلازم تكون متسطبة:

```
pip install neotime
```

## الكلمات اللي بتضيفها

**103 عنصراً عربياً** (الدوال: 99، الثوابت: 4).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `نيوتيم_اريثميتيك_راوند_هالف_إلى_يفين` | `neotime.arithmetic.round_half_to_even` | دالة |
| `نيوتيم_اريثميتيك_سيجنوم` | `neotime.arithmetic.signum` | دالة |
| `نيوتيم_اريثميتيك_متماثل_ديفمود` | `neotime.arithmetic.symmetric_divmod` | دالة |
| `نيوتيم_اريثميتيك_نانو_أضف` | `neotime.arithmetic.nano_add` | دالة |
| `نيوتيم_اريثميتيك_نانو_ديف` | `neotime.arithmetic.nano_div` | دالة |
| `نيوتيم_اريثميتيك_نانو_ديفمود` | `neotime.arithmetic.nano_divmod` | دالة |
| `نيوتيم_اريثميتيك_نانو_سوب` | `neotime.arithmetic.nano_sub` | دالة |
| `نيوتيم_اريثميتيك_نانو_مود` | `neotime.arithmetic.nano_mod` | دالة |
| `نيوتيم_اريثميتيك_نانو_مول` | `neotime.arithmetic.nano_mul` | دالة |
| `نيوتيم_تاريخ` | `neotime.Date` | دالة |
| `نيوتيم_تاريخ_أيام_ين_سنة` | `neotime.Date.days_in_year` | دالة |
| `نيوتيم_تاريخ_أيام_ين_شهر` | `neotime.Date.days_in_month` | دالة |
| `نيوتيم_تاريخ_إلى_ترتيبي` | `neotime.Date.to_ordinal` | دالة |
| `نيوتيم_تاريخ_إلى_كلوك_وقت` | `neotime.Date.to_clock_time` | دالة |
| `نيوتيم_تاريخ_إلى_ناتيف` | `neotime.Date.to_native` | دالة |
| `نيوتيم_تاريخ_بارس` | `neotime.Date.parse` | دالة |
| `نيوتيم_تاريخ_تودي` | `neotime.Date.today` | دالة |
| `نيوتيم_تاريخ_ريبلاك` | `neotime.Date.replace` | دالة |
| `نيوتيم_تاريخ_فروم_ترتيبي` | `neotime.Date.from_ordinal` | دالة |
| `نيوتيم_تاريخ_فروم_تيميستامب` | `neotime.Date.from_timestamp` | دالة |
| `نيوتيم_تاريخ_فروم_كلوك_وقت` | `neotime.Date.from_clock_time` | دالة |
| `نيوتيم_تاريخ_فروم_ناتيف` | `neotime.Date.from_native` | دالة |
| `نيوتيم_تاريخ_فروم_يسو_فورمات` | `neotime.Date.from_iso_format` | دالة |
| `نيوتيم_تاريخ_هل_ليب_سنة` | `neotime.Date.is_leap_year` | دالة |
| `نيوتيم_تاريخ_وتك_تودي` | `neotime.Date.utc_today` | دالة |
| `نيوتيم_تاريخ_وتك_فروم_تيميستامب` | `neotime.Date.utc_from_timestamp` | دالة |
| `نيوتيم_تاريخ_وقت_صف` | `neotime.Date.time_tuple` | دالة |
| `نيوتيم_تاريخ_ووقت` | `neotime.DateTime` | دالة |
| `نيوتيم_تاريخ_ووقت_إلى_ترتيبي` | `neotime.DateTime.to_ordinal` | دالة |
| `نيوتيم_تاريخ_ووقت_إلى_كلوك_وقت` | `neotime.DateTime.to_clock_time` | دالة |
| `نيوتيم_تاريخ_ووقت_إلى_ناتيف` | `neotime.DateTime.to_native` | دالة |
| `نيوتيم_تاريخ_ووقت_اس_تيميزون` | `neotime.DateTime.as_timezone` | دالة |
| `نيوتيم_تاريخ_ووقت_بارس` | `neotime.DateTime.parse` | دالة |
| `نيوتيم_تاريخ_ووقت_تاريخ` | `neotime.DateTime.date` | دالة |
| `نيوتيم_تاريخ_ووقت_تزنام` | `neotime.DateTime.tzname` | دالة |
| `نيوتيم_تاريخ_ووقت_تيميتز` | `neotime.DateTime.timetz` | دالة |
| `نيوتيم_تاريخ_ووقت_دست` | `neotime.DateTime.dst` | دالة |
| `نيوتيم_تاريخ_ووقت_ريبلاك` | `neotime.DateTime.replace` | دالة |
| `نيوتيم_تاريخ_ووقت_فروم_ترتيبي` | `neotime.DateTime.from_ordinal` | دالة |
| `نيوتيم_تاريخ_ووقت_فروم_تيميستامب` | `neotime.DateTime.from_timestamp` | دالة |
| `نيوتيم_تاريخ_ووقت_فروم_كلوك_وقت` | `neotime.DateTime.from_clock_time` | دالة |
| `نيوتيم_تاريخ_ووقت_فروم_ناتيف` | `neotime.DateTime.from_native` | دالة |
| `نيوتيم_تاريخ_ووقت_فروم_يسو_فورمات` | `neotime.DateTime.from_iso_format` | دالة |
| `نيوتيم_تاريخ_ووقت_كومبين` | `neotime.DateTime.combine` | دالة |
| `نيوتيم_تاريخ_ووقت_نو` | `neotime.DateTime.now` | دالة |
| `نيوتيم_تاريخ_ووقت_وتك_فروم_تيميستامب` | `neotime.DateTime.utc_from_timestamp` | دالة |
| `نيوتيم_تاريخ_ووقت_وتك_نو` | `neotime.DateTime.utc_now` | دالة |
| `نيوتيم_تاريخ_ووقت_وتك_وفسيت` | `neotime.DateTime.utc_offset` | دالة |
| `نيوتيم_تاريخ_ووقت_وتك_وقت_صف` | `neotime.DateTime.utc_time_tuple` | دالة |
| `نيوتيم_تاريخ_ووقت_وقت` | `neotime.DateTime.time` | دالة |
| `نيوتيم_تاريخ_ووقت_وقت_صف` | `neotime.DateTime.time_tuple` | دالة |
| `نيوتيم_تاريخ_ووقت_ويكدي` | `neotime.DateTime.weekday` | دالة |
| `نيوتيم_تاريخ_ووقت_يسو_فورمات` | `neotime.DateTime.iso_format` | دالة |
| `نيوتيم_تاريخ_ووقت_يسو_كاليندار` | `neotime.DateTime.iso_calendar` | دالة |
| `نيوتيم_تاريخ_ووقت_يسو_ويكدي` | `neotime.DateTime.iso_weekday` | دالة |
| `نيوتيم_تاريخ_ويكدي` | `neotime.Date.weekday` | دالة |
| `نيوتيم_تاريخ_يسو_فورمات` | `neotime.Date.iso_format` | دالة |
| `نيوتيم_تاريخ_يسو_كاليندار` | `neotime.Date.iso_calendar` | دالة |
| `نيوتيم_تاريخ_يسو_ويكدي` | `neotime.Date.iso_weekday` | دالة |
| `نيوتيم_دوراتيون` | `neotime.Duration` | دالة |
| `نيوتيم_دوراتيون_فروم_يسو_فورمات` | `neotime.Duration.from_iso_format` | دالة |
| `نيوتيم_دوراتيون_فروميسوفورمات` | `neotime.Duration.fromisoformat` | دالة |
| `نيوتيم_دوراتيون_يسو_فورمات` | `neotime.Duration.iso_format` | دالة |
| `نيوتيم_كلوك` | `neotime.Clock` | دالة |
| `نيوتيم_كلوك_افيلابل` | `neotime.Clock.available` | دالة |
| `نيوتيم_كلوك_بريسيسيون` | `neotime.Clock.precision` | دالة |
| `نيوتيم_كلوك_لوكال_وفسيت` | `neotime.Clock.local_offset` | دالة |
| `نيوتيم_كلوك_لوكال_وقت` | `neotime.Clock.local_time` | دالة |
| `نيوتيم_كلوك_وتك_وقت` | `neotime.Clock.utc_time` | دالة |
| `نيوتيم_كلوك_وقت` | `neotime.ClockTime` | دالة |
| `نيوتيم_كلوك_يمبليمينتاتيونس_PEP_564_كلوك` | `neotime.clock_implementations.PEP564Clock` | دالة |
| `نيوتيم_كلوك_يمبليمينتاتيونس_PEP_564_كلوك_افيلابل` | `neotime.clock_implementations.PEP564Clock.available` | دالة |
| `نيوتيم_كلوك_يمبليمينتاتيونس_PEP_564_كلوك_بريسيسيون` | `neotime.clock_implementations.PEP564Clock.precision` | دالة |
| `نيوتيم_كلوك_يمبليمينتاتيونس_PEP_564_كلوك_وتك_وقت` | `neotime.clock_implementations.PEP564Clock.utc_time` | دالة |
| `نيوتيم_كلوك_يمبليمينتاتيونس_ساف_كلوك` | `neotime.clock_implementations.SafeClock` | دالة |
| `نيوتيم_كلوك_يمبليمينتاتيونس_ساف_كلوك_افيلابل` | `neotime.clock_implementations.SafeClock.available` | دالة |
| `نيوتيم_كلوك_يمبليمينتاتيونس_ساف_كلوك_بريسيسيون` | `neotime.clock_implementations.SafeClock.precision` | دالة |
| `نيوتيم_كلوك_يمبليمينتاتيونس_ساف_كلوك_وتك_وقت` | `neotime.clock_implementations.SafeClock.utc_time` | دالة |
| `نيوتيم_كلوك_يمبليمينتاتيونس_ليب_C_كلوك` | `neotime.clock_implementations.LibCClock` | دالة |
| `نيوتيم_كلوك_يمبليمينتاتيونس_ليب_C_كلوك_افيلابل` | `neotime.clock_implementations.LibCClock.available` | دالة |
| `نيوتيم_كلوك_يمبليمينتاتيونس_ليب_C_كلوك_بريسيسيون` | `neotime.clock_implementations.LibCClock.precision` | دالة |
| `نيوتيم_كلوك_يمبليمينتاتيونس_ليب_C_كلوك_وتك_وقت` | `neotime.clock_implementations.LibCClock.utc_time` | دالة |
| `نيوتيم_ميتاكلاسيس_تاريخ_نوع` | `neotime.metaclasses.DateType` | دالة |
| `نيوتيم_ميتاكلاسيس_تاريخ_وقت_نوع` | `neotime.metaclasses.DateTimeType` | دالة |
| `نيوتيم_ميتاكلاسيس_وقت_نوع` | `neotime.metaclasses.TimeType` | دالة |
| `نيوتيم_وقت` | `neotime.Time` | دالة |
| `نيوتيم_وقت_إلى_كلوك_وقت` | `neotime.Time.to_clock_time` | دالة |
| `نيوتيم_وقت_إلى_ناتيف` | `neotime.Time.to_native` | دالة |
| `نيوتيم_وقت_تزنام` | `neotime.Time.tzname` | دالة |
| `نيوتيم_وقت_دست` | `neotime.Time.dst` | دالة |
| `نيوتيم_وقت_ريبلاك` | `neotime.Time.replace` | دالة |
| `نيوتيم_وقت_فروم_تيكس` | `neotime.Time.from_ticks` | دالة |
| `نيوتيم_وقت_فروم_كلوك_وقت` | `neotime.Time.from_clock_time` | دالة |
| `نيوتيم_وقت_فروم_ناتيف` | `neotime.Time.from_native` | دالة |
| `نيوتيم_وقت_فروم_يسو_فورمات` | `neotime.Time.from_iso_format` | دالة |
| `نيوتيم_وقت_نو` | `neotime.Time.now` | دالة |
| `نيوتيم_وقت_وتك_نو` | `neotime.Time.utc_now` | دالة |
| `نيوتيم_وقت_وتك_وفسيت` | `neotime.Time.utc_offset` | دالة |
| `نيوتيم_وقت_يسو_فورمات` | `neotime.Time.iso_format` | دالة |
| `نيوتيم_MAX_INT64` | `neotime.MAX_INT64` | ثابت |
| `نيوتيم_MAX_YEAR` | `neotime.MAX_YEAR` | ثابت |
| `نيوتيم_MIN_INT64` | `neotime.MIN_INT64` | ثابت |
| `نيوتيم_MIN_YEAR` | `neotime.MIN_YEAR` | ثابت |
