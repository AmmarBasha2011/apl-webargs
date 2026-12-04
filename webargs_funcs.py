"""مولّد تلقائياً — مكتبة webargs لـ APL.

مكتبة webargs للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية webargs، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

WEBARGS_FUNCS = {
    "ويبارجس_اسينكبارسير_اسينك_بارسير": "webargs.asyncparser.AsyncParser",
    "ويبارجس_اسينكبارسير_اسينك_بارسير_بارس": "webargs.asyncparser.AsyncParser.parse",
    "ويبارجس_بوتليبارسير_بوتل_بارسير": "webargs.bottleparser.BottleParser",
    "ويبارجس_بوتليبارسير_بوتل_بارسير_جلب_افتراضي_ريكويست": "webargs.bottleparser.BottleParser.get_default_request",
    "ويبارجس_بوتليبارسير_بوتل_بارسير_حمّل_فورم": "webargs.bottleparser.BottleParser.load_form",
    "ويبارجس_بوتليبارسير_بوتل_بارسير_حمّل_فيليس": "webargs.bottleparser.BottleParser.load_files",
    "ويبارجس_بوتليبارسير_بوتل_بارسير_حمّل_كوكيس": "webargs.bottleparser.BottleParser.load_cookies",
    "ويبارجس_بوتليبارسير_بوتل_بارسير_حمّل_كويريسترينج": "webargs.bottleparser.BottleParser.load_querystring",
    "ويبارجس_بوتليبارسير_بوتل_بارسير_حمّل_هيديرس": "webargs.bottleparser.BottleParser.load_headers",
    "ويبارجس_بوتليبارسير_بوتل_بارسير_هاندل_خطأ": "webargs.bottleparser.BottleParser.handle_error",
    "ويبارجس_تورنادوبارسير_HTTP_خطأ": "webargs.tornadoparser.HTTPError",
    "ويبارجس_تورنادوبارسير_تورنادو_بارسير": "webargs.tornadoparser.TornadoParser",
    "ويبارجس_تورنادوبارسير_تورنادو_بارسير_جلب_ريكويست_فروم_عرض_ارجس": "webargs.tornadoparser.TornadoParser.get_request_from_view_args",
    "ويبارجس_تورنادوبارسير_تورنادو_بارسير_حمّل_فورم": "webargs.tornadoparser.TornadoParser.load_form",
    "ويبارجس_تورنادوبارسير_تورنادو_بارسير_حمّل_فيليس": "webargs.tornadoparser.TornadoParser.load_files",
    "ويبارجس_تورنادوبارسير_تورنادو_بارسير_حمّل_كوكيس": "webargs.tornadoparser.TornadoParser.load_cookies",
    "ويبارجس_تورنادوبارسير_تورنادو_بارسير_حمّل_كويريسترينج": "webargs.tornadoparser.TornadoParser.load_querystring",
    "ويبارجس_تورنادوبارسير_تورنادو_بارسير_حمّل_هيديرس": "webargs.tornadoparser.TornadoParser.load_headers",
    "ويبارجس_تورنادوبارسير_تورنادو_بارسير_هاندل_خطأ": "webargs.tornadoparser.TornadoParser.handle_error",
    "ويبارجس_تورنادوبارسير_هل_جسون_ريكويست": "webargs.tornadoparser.is_json_request",
    "ويبارجس_تورنادوبارسير_ويب_ارجس_تورنادو_كوكيس_مولتي_قاموس_بروكسي": "webargs.tornadoparser.WebArgsTornadoCookiesMultiDictProxy",
    "ويبارجس_تورنادوبارسير_ويب_ارجس_تورنادو_مولتي_قاموس_بروكسي": "webargs.tornadoparser.WebArgsTornadoMultiDictProxy",
    "ويبارجس_دجانجوبارسير_دجانجو_بارسير": "webargs.djangoparser.DjangoParser",
    "ويبارجس_دجانجوبارسير_دجانجو_بارسير_جلب_ريكويست_فروم_عرض_ارجس": "webargs.djangoparser.DjangoParser.get_request_from_view_args",
    "ويبارجس_دجانجوبارسير_دجانجو_بارسير_حمّل_فورم": "webargs.djangoparser.DjangoParser.load_form",
    "ويبارجس_دجانجوبارسير_دجانجو_بارسير_حمّل_فيليس": "webargs.djangoparser.DjangoParser.load_files",
    "ويبارجس_دجانجوبارسير_دجانجو_بارسير_حمّل_كوكيس": "webargs.djangoparser.DjangoParser.load_cookies",
    "ويبارجس_دجانجوبارسير_دجانجو_بارسير_حمّل_كويريسترينج": "webargs.djangoparser.DjangoParser.load_querystring",
    "ويبارجس_دجانجوبارسير_دجانجو_بارسير_حمّل_هيديرس": "webargs.djangoparser.DjangoParser.load_headers",
    "ويبارجس_دجانجوبارسير_هل_جسون_ريكويست": "webargs.djangoparser.is_json_request",
    "ويبارجس_فالكونبارسير_HTTP_خطأ": "webargs.falconparser.HTTPError",
    "ويبارجس_فالكونبارسير_HTTP_خطأ_إلى_قاموس": "webargs.falconparser.HTTPError.to_dict",
    "ويبارجس_فالكونبارسير_بارس_فورم_بودي": "webargs.falconparser.parse_form_body",
    "ويبارجس_فالكونبارسير_فالكون_بارسير": "webargs.falconparser.FalconParser",
    "ويبارجس_فالكونبارسير_فالكون_بارسير_جلب_ريكويست_فروم_عرض_ارجس": "webargs.falconparser.FalconParser.get_request_from_view_args",
    "ويبارجس_فالكونبارسير_فالكون_بارسير_حمّل_فورم": "webargs.falconparser.FalconParser.load_form",
    "ويبارجس_فالكونبارسير_فالكون_بارسير_حمّل_فيليس": "webargs.falconparser.FalconParser.load_files",
    "ويبارجس_فالكونبارسير_فالكون_بارسير_حمّل_كوكيس": "webargs.falconparser.FalconParser.load_cookies",
    "ويبارجس_فالكونبارسير_فالكون_بارسير_حمّل_كويريسترينج": "webargs.falconparser.FalconParser.load_querystring",
    "ويبارجس_فالكونبارسير_فالكون_بارسير_حمّل_ميديا": "webargs.falconparser.FalconParser.load_media",
    "ويبارجس_فالكونبارسير_فالكون_بارسير_حمّل_هيديرس": "webargs.falconparser.FalconParser.load_headers",
    "ويبارجس_فالكونبارسير_فالكون_بارسير_هاندل_خطأ": "webargs.falconparser.FalconParser.handle_error",
    "ويبارجس_فالكونبارسير_هل_جسون_ريكويست": "webargs.falconparser.is_json_request",
    "ويبارجس_فلاسكبارسير_ابورت": "webargs.flaskparser.abort",
    "ويبارجس_فلاسكبارسير_فلاسك_بارسير": "webargs.flaskparser.FlaskParser",
    "ويبارجس_فلاسكبارسير_فلاسك_بارسير_جلب_افتراضي_ريكويست": "webargs.flaskparser.FlaskParser.get_default_request",
    "ويبارجس_فلاسكبارسير_فلاسك_بارسير_حمّل_عرض_ارجس": "webargs.flaskparser.FlaskParser.load_view_args",
    "ويبارجس_فلاسكبارسير_فلاسك_بارسير_حمّل_فورم": "webargs.flaskparser.FlaskParser.load_form",
    "ويبارجس_فلاسكبارسير_فلاسك_بارسير_حمّل_فيليس": "webargs.flaskparser.FlaskParser.load_files",
    "ويبارجس_فلاسكبارسير_فلاسك_بارسير_حمّل_كوكيس": "webargs.flaskparser.FlaskParser.load_cookies",
    "ويبارجس_فلاسكبارسير_فلاسك_بارسير_حمّل_كويريسترينج": "webargs.flaskparser.FlaskParser.load_querystring",
    "ويبارجس_فلاسكبارسير_فلاسك_بارسير_حمّل_هيديرس": "webargs.flaskparser.FlaskParser.load_headers",
    "ويبارجس_فلاسكبارسير_فلاسك_بارسير_هاندل_خطأ": "webargs.flaskparser.FlaskParser.handle_error",
    "ويبارجس_فلاسكبارسير_هل_جسون_ريكويست": "webargs.flaskparser.is_json_request",
    "ويبارجس_فيلدس_ديليميتيد_صف": "webargs.fields.DelimitedTuple",
    "ويبارجس_فيلدس_ديليميتيد_فيلد_ميكسين": "webargs.fields.DelimitedFieldMixin",
    "ويبارجس_فيلدس_ديليميتيد_قائمة": "webargs.fields.DelimitedList",
    "ويبارجس_فيلدس_نيستيد": "webargs.fields.Nested",
    "ويبارجس_كور_بارس_جسون": "webargs.core.parse_json",
    "ويبارجس_كور_بارسير": "webargs.core.Parser",
    "ويبارجس_كور_بارسير_اسينك_بارس": "webargs.core.Parser.async_parse",
    "ويبارجس_كور_بارسير_بارس": "webargs.core.Parser.parse",
    "ويبارجس_كور_بارسير_بر_حمّل": "webargs.core.Parser.pre_load",
    "ويبارجس_كور_بارسير_جلب_افتراضي_ارج_اسم": "webargs.core.Parser.get_default_arg_name",
    "ويبارجس_كور_بارسير_جلب_افتراضي_ريكويست": "webargs.core.Parser.get_default_request",
    "ويبارجس_كور_بارسير_جلب_ريكويست_فروم_عرض_ارجس": "webargs.core.Parser.get_request_from_view_args",
    "ويبارجس_كور_بارسير_حمّل_جسون": "webargs.core.Parser.load_json",
    "ويبارجس_كور_بارسير_حمّل_جسون_ور_فورم": "webargs.core.Parser.load_json_or_form",
    "ويبارجس_كور_بارسير_حمّل_فورم": "webargs.core.Parser.load_form",
    "ويبارجس_كور_بارسير_حمّل_فيليس": "webargs.core.Parser.load_files",
    "ويبارجس_كور_بارسير_حمّل_كوكيس": "webargs.core.Parser.load_cookies",
    "ويبارجس_كور_بارسير_حمّل_كويريسترينج": "webargs.core.Parser.load_querystring",
    "ويبارجس_كور_بارسير_حمّل_هيديرس": "webargs.core.Parser.load_headers",
    "ويبارجس_كور_بارسير_خطأ_هاندلير": "webargs.core.Parser.error_handler",
    "ويبارجس_كور_بارسير_لوكاتيون_لودير": "webargs.core.Parser.location_loader",
    "ويبارجس_كور_بارسير_هاندل_خطأ": "webargs.core.Parser.handle_error",
    "ويبارجس_كور_بارسير_وس_ارجس": "webargs.core.Parser.use_args",
    "ويبارجس_كور_بارسير_وس_كوارجس": "webargs.core.Parser.use_kwargs",
    "ويبارجس_كور_جلب_ميميتيب": "webargs.core.get_mimetype",
    "ويبارجس_كور_هل_جسون": "webargs.core.is_json",
    "ويبارجس_مولتيديكتبروكسي_مولتي_قاموس_بروكسي": "webargs.multidictproxy.MultiDictProxy",
    "ويبارجس_يوهتبارسير_HTTP_ونبروسيسابل_ينتيتي": "webargs.aiohttpparser.HTTPUnprocessableEntity",
    "ويبارجس_يوهتبارسير_هل_جسون_ريكويست": "webargs.aiohttpparser.is_json_request",
    "ويبارجس_يوهتبارسير_يوهتب_بارسير": "webargs.aiohttpparser.AIOHTTPParser",
    "ويبارجس_يوهتبارسير_يوهتب_بارسير_جلب_ريكويست_فروم_عرض_ارجس": "webargs.aiohttpparser.AIOHTTPParser.get_request_from_view_args",
    "ويبارجس_يوهتبارسير_يوهتب_بارسير_حمّل_جسون": "webargs.aiohttpparser.AIOHTTPParser.load_json",
    "ويبارجس_يوهتبارسير_يوهتب_بارسير_حمّل_جسون_ور_فورم": "webargs.aiohttpparser.AIOHTTPParser.load_json_or_form",
    "ويبارجس_يوهتبارسير_يوهتب_بارسير_حمّل_طابق_معلومات": "webargs.aiohttpparser.AIOHTTPParser.load_match_info",
    "ويبارجس_يوهتبارسير_يوهتب_بارسير_حمّل_فورم": "webargs.aiohttpparser.AIOHTTPParser.load_form",
    "ويبارجس_يوهتبارسير_يوهتب_بارسير_حمّل_فيليس": "webargs.aiohttpparser.AIOHTTPParser.load_files",
    "ويبارجس_يوهتبارسير_يوهتب_بارسير_حمّل_كوكيس": "webargs.aiohttpparser.AIOHTTPParser.load_cookies",
    "ويبارجس_يوهتبارسير_يوهتب_بارسير_حمّل_كويريسترينج": "webargs.aiohttpparser.AIOHTTPParser.load_querystring",
    "ويبارجس_يوهتبارسير_يوهتب_بارسير_حمّل_هيديرس": "webargs.aiohttpparser.AIOHTTPParser.load_headers",
    "ويبارجس_يوهتبارسير_يوهتب_بارسير_هاندل_خطأ": "webargs.aiohttpparser.AIOHTTPParser.handle_error",
}

WEBARGS_CONSTS = {
    "ويبارجس_فالكونبارسير_HTTP_422": "webargs.falconparser.HTTP_422",
    "ويبارجس_فالكونبارسير_فالكون_بارسير_افتراضي_لوكاتيون": "webargs.falconparser.FalconParser.DEFAULT_LOCATION",
    "ويبارجس_كور_افتراضي_فاليداتيون_ستاتوس": "webargs.core.DEFAULT_VALIDATION_STATUS",
    "ويبارجس_كور_بارسير_USE_ARGS_بوسيتيونال": "webargs.core.Parser.USE_ARGS_POSITIONAL",
    "ويبارجس_كور_بارسير_افتراضي_فاليداتيون_ستاتوس": "webargs.core.Parser.DEFAULT_VALIDATION_STATUS",
    "ويبارجس_كور_بارسير_افتراضي_فاليداتيون_ميساج": "webargs.core.Parser.DEFAULT_VALIDATION_MESSAGE",
    "ويبارجس_كور_بارسير_افتراضي_لوكاتيون": "webargs.core.Parser.DEFAULT_LOCATION",
    "ويبارجس_يوهتبارسير_RAISE": "webargs.aiohttpparser.RAISE",
}

IMPORT_MODULES = ['webargs', 'webargs.aiohttpparser', 'webargs.asyncparser', 'webargs.bottleparser', 'webargs.core', 'webargs.djangoparser', 'webargs.falconparser', 'webargs.fields', 'webargs.flaskparser', 'webargs.multidictproxy', 'webargs.tornadoparser']
IMPORT_CHECK = r"(?<![\w.])(?:webargs)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

WEBARGS_HELP = [
    "# webargs - مكتبة webargs للغة APL",
]

_WEBARGS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _webargs_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in WEBARGS_CONSTS:
        return WEBARGS_CONSTS[word]
    if word in WEBARGS_FUNCS:
        return WEBARGS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def WEBARGS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _WEBARGS_TOKEN.sub(_webargs_replace, text)
