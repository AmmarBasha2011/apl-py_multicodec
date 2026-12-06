"""مولّد تلقائياً — مكتبة py_multicodec لـ APL.

مكتبة multicodec للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية multicodec، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PY_MULTICODEC_FUNCS = {
    "مولتيكوديك_سيرياليزاتيون_JSON_كوديك": "multicodec.serialization.JSONCodec",
    "مولتيكوديك_سيرياليزاتيون_جلب_ريجيستيريد_كوديك": "multicodec.serialization.get_registered_codec",
    "مولتيكوديك_سيرياليزاتيون_ديكود": "multicodec.serialization.decode",
    "مولتيكوديك_سيرياليزاتيون_راو_كوديك": "multicodec.serialization.RawCodec",
    "مولتيكوديك_سيرياليزاتيون_ريجيستير_كوديك": "multicodec.serialization.register_codec",
    "مولتيكوديك_سيرياليزاتيون_قائمة_ريجيستيريد_كوديكس": "multicodec.serialization.list_registered_codecs",
    "مولتيكوديك_سيرياليزاتيون_كوديك": "multicodec.serialization.Codec",
    "مولتيكوديك_سيرياليزاتيون_كوديك_ديكود": "multicodec.serialization.Codec.decode",
    "مولتيكوديك_سيرياليزاتيون_كوديك_ديكود_راو": "multicodec.serialization.Codec.decode_raw",
    "مولتيكوديك_سيرياليزاتيون_كوديك_ينكود": "multicodec.serialization.Codec.encode",
    "مولتيكوديك_سيرياليزاتيون_هل_كوديك_ريجيستيريد": "multicodec.serialization.is_codec_registered",
    "مولتيكوديك_سيرياليزاتيون_ونريجيستير_كوديك": "multicodec.serialization.unregister_codec",
    "مولتيكوديك_سيرياليزاتيون_ينكود": "multicodec.serialization.encode",
    "مولتيكوديك_كود_كنون_كوديس": "multicodec.code.known_codes",
    "مولتيكوديك_كود_كود": "multicodec.code.Code",
    "مولتيكوديك_كود_كود_تاج": "multicodec.code.Code.tag",
    "مولتيكوديك_كود_كود_ضبط": "multicodec.code.Code.set",
    "مولتيكوديك_كود_كود_فروم_نص": "multicodec.code.Code.from_string",
    "مولتيكوديك_كود_هل_ريسيرفيد": "multicodec.code.is_reserved",
    "مولتيكوديك_مولتيكوديك_أضف_بريفيكس": "multicodec.multicodec.add_prefix",
    "مولتيكوديك_مولتيكوديك_احذف_بريفيكس": "multicodec.multicodec.remove_prefix",
    "مولتيكوديك_مولتيكوديك_جلب_بريفيكس": "multicodec.multicodec.get_prefix",
    "مولتيكوديك_مولتيكوديك_جلب_كوديك": "multicodec.multicodec.get_codec",
    "مولتيكوديك_مولتيكوديك_هل_كوديك": "multicodec.multicodec.is_codec",
    "مولتيكوديك_مولتيكوديك_يكستراكت_بريفيكس": "multicodec.multicodec.extract_prefix",
    "مولتيكوديك_يكسيبتيونس_ديكود_خطأ": "multicodec.exceptions.DecodeError",
    "مولتيكوديك_يكسيبتيونس_كوديك_خطأ": "multicodec.exceptions.CodecError",
    "مولتيكوديك_يكسيبتيونس_مولتيكوديك_خطأ": "multicodec.exceptions.MulticodecError",
    "مولتيكوديك_يكسيبتيونس_ونكنون_كوديك_خطأ": "multicodec.exceptions.UnknownCodecError",
    "مولتيكوديك_يكسيبتيونس_ينكود_خطأ": "multicodec.exceptions.EncodeError",
}

PY_MULTICODEC_CONSTS = {
    "مولتيكوديك_ريسيرفيد_END": "multicodec.RESERVED_END",
    "مولتيكوديك_ريسيرفيد_START": "multicodec.RESERVED_START",
    "مولتيكوديك_كود_ريسيرفيد_END": "multicodec.code.RESERVED_END",
    "مولتيكوديك_كود_ريسيرفيد_START": "multicodec.code.RESERVED_START",
}

IMPORT_MODULES = ['multicodec', 'multicodec.code', 'multicodec.exceptions', 'multicodec.multicodec', 'multicodec.serialization']
IMPORT_CHECK = r"(?<![\w.])(?:multicodec)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PY_MULTICODEC_HELP = [
    "# py_multicodec - مكتبة multicodec للغة APL",
]

_PY_MULTICODEC_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _py_multicodec_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PY_MULTICODEC_CONSTS:
        return PY_MULTICODEC_CONSTS[word]
    if word in PY_MULTICODEC_FUNCS:
        return PY_MULTICODEC_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PY_MULTICODEC_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PY_MULTICODEC_TOKEN.sub(_py_multicodec_replace, text)
