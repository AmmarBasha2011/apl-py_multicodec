# مكتبة py_multicodec للغة APL

مكتبة multicodec للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `multicodec`.

## التثبيت

```
عمار مكتبة تحميل py_multicodec
```

أو من داخل مشروعك:

```apl
استورد multicodec
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `multicodec`، فلازم تكون متسطبة:

```
pip install py-multicodec
```

## الكلمات اللي بتضيفها

**34 عنصراً عربياً** (الدوال: 30، الثوابت: 4).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `مولتيكوديك_سيرياليزاتيون_JSON_كوديك` | `multicodec.serialization.JSONCodec` | دالة |
| `مولتيكوديك_سيرياليزاتيون_جلب_ريجيستيريد_كوديك` | `multicodec.serialization.get_registered_codec` | دالة |
| `مولتيكوديك_سيرياليزاتيون_ديكود` | `multicodec.serialization.decode` | دالة |
| `مولتيكوديك_سيرياليزاتيون_راو_كوديك` | `multicodec.serialization.RawCodec` | دالة |
| `مولتيكوديك_سيرياليزاتيون_ريجيستير_كوديك` | `multicodec.serialization.register_codec` | دالة |
| `مولتيكوديك_سيرياليزاتيون_قائمة_ريجيستيريد_كوديكس` | `multicodec.serialization.list_registered_codecs` | دالة |
| `مولتيكوديك_سيرياليزاتيون_كوديك` | `multicodec.serialization.Codec` | دالة |
| `مولتيكوديك_سيرياليزاتيون_كوديك_ديكود` | `multicodec.serialization.Codec.decode` | دالة |
| `مولتيكوديك_سيرياليزاتيون_كوديك_ديكود_راو` | `multicodec.serialization.Codec.decode_raw` | دالة |
| `مولتيكوديك_سيرياليزاتيون_كوديك_ينكود` | `multicodec.serialization.Codec.encode` | دالة |
| `مولتيكوديك_سيرياليزاتيون_هل_كوديك_ريجيستيريد` | `multicodec.serialization.is_codec_registered` | دالة |
| `مولتيكوديك_سيرياليزاتيون_ونريجيستير_كوديك` | `multicodec.serialization.unregister_codec` | دالة |
| `مولتيكوديك_سيرياليزاتيون_ينكود` | `multicodec.serialization.encode` | دالة |
| `مولتيكوديك_كود_كنون_كوديس` | `multicodec.code.known_codes` | دالة |
| `مولتيكوديك_كود_كود` | `multicodec.code.Code` | دالة |
| `مولتيكوديك_كود_كود_تاج` | `multicodec.code.Code.tag` | دالة |
| `مولتيكوديك_كود_كود_ضبط` | `multicodec.code.Code.set` | دالة |
| `مولتيكوديك_كود_كود_فروم_نص` | `multicodec.code.Code.from_string` | دالة |
| `مولتيكوديك_كود_هل_ريسيرفيد` | `multicodec.code.is_reserved` | دالة |
| `مولتيكوديك_مولتيكوديك_أضف_بريفيكس` | `multicodec.multicodec.add_prefix` | دالة |
| `مولتيكوديك_مولتيكوديك_احذف_بريفيكس` | `multicodec.multicodec.remove_prefix` | دالة |
| `مولتيكوديك_مولتيكوديك_جلب_بريفيكس` | `multicodec.multicodec.get_prefix` | دالة |
| `مولتيكوديك_مولتيكوديك_جلب_كوديك` | `multicodec.multicodec.get_codec` | دالة |
| `مولتيكوديك_مولتيكوديك_هل_كوديك` | `multicodec.multicodec.is_codec` | دالة |
| `مولتيكوديك_مولتيكوديك_يكستراكت_بريفيكس` | `multicodec.multicodec.extract_prefix` | دالة |
| `مولتيكوديك_يكسيبتيونس_ديكود_خطأ` | `multicodec.exceptions.DecodeError` | دالة |
| `مولتيكوديك_يكسيبتيونس_كوديك_خطأ` | `multicodec.exceptions.CodecError` | دالة |
| `مولتيكوديك_يكسيبتيونس_مولتيكوديك_خطأ` | `multicodec.exceptions.MulticodecError` | دالة |
| `مولتيكوديك_يكسيبتيونس_ونكنون_كوديك_خطأ` | `multicodec.exceptions.UnknownCodecError` | دالة |
| `مولتيكوديك_يكسيبتيونس_ينكود_خطأ` | `multicodec.exceptions.EncodeError` | دالة |
| `مولتيكوديك_ريسيرفيد_END` | `multicodec.RESERVED_END` | ثابت |
| `مولتيكوديك_ريسيرفيد_START` | `multicodec.RESERVED_START` | ثابت |
| `مولتيكوديك_كود_ريسيرفيد_END` | `multicodec.code.RESERVED_END` | ثابت |
| `مولتيكوديك_كود_ريسيرفيد_START` | `multicodec.code.RESERVED_START` | ثابت |
