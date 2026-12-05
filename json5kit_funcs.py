"""مولّد تلقائياً — مكتبة json5kit لـ APL.

مكتبة json5kit للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية json5kit، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

JSON5KIT_FUNCS = {
    "جسون_5_كيت_بارس": "json5kit.parse",
    "جسون_5_كيت_جسون_5_بارس_خطأ": "json5kit.Json5ParseError",
    "جسون_5_كيت_جسون_5_بارسير": "json5kit.Json5Parser",
    "جسون_5_كيت_جسون_5_بارسير_ادفانك": "json5kit.Json5Parser.advance",
    "جسون_5_كيت_جسون_5_بارسير_استهلك": "json5kit.Json5Parser.consume",
    "جسون_5_كيت_جسون_5_بارسير_اطّلع": "json5kit.Json5Parser.peek",
    "جسون_5_كيت_جسون_5_بارسير_اطّلع_التالي": "json5kit.Json5Parser.peek_next",
    "جسون_5_كيت_جسون_5_بارسير_اطّلع_نون_وهيتيسباك": "json5kit.Json5Parser.peek_non_whitespace",
    "جسون_5_كيت_جسون_5_بارسير_اقرأ_حرف": "json5kit.Json5Parser.read_char",
    "جسون_5_كيت_جسون_5_بارسير_بارس": "json5kit.Json5Parser.parse",
    "جسون_5_كيت_جسون_5_بارسير_بارس_اري": "json5kit.Json5Parser.parse_array",
    "جسون_5_كيت_جسون_5_بارسير_بارس_اري_ميمبير": "json5kit.Json5Parser.parse_array_member",
    "جسون_5_كيت_جسون_5_بارسير_بارس_بريميتيف": "json5kit.Json5Parser.parse_primitive",
    "جسون_5_كيت_جسون_5_بارسير_بارس_تريفيا": "json5kit.Json5Parser.parse_trivia",
    "جسون_5_كيت_جسون_5_بارسير_بارس_رقم": "json5kit.Json5Parser.parse_number",
    "جسون_5_كيت_جسون_5_بارسير_بارس_نص": "json5kit.Json5Parser.parse_string",
    "جسون_5_كيت_جسون_5_بارسير_بارس_نود": "json5kit.Json5Parser.parse_node",
    "جسون_5_كيت_جسون_5_بارسير_بارس_وبجيكت": "json5kit.Json5Parser.parse_object",
    "جسون_5_كيت_جسون_5_بارسير_بارس_وبجيكت_ينتري": "json5kit.Json5Parser.parse_object_entry",
    "جسون_5_كيت_جسون_5_بارسير_بارس_يدينتيفير": "json5kit.Json5Parser.parse_identifier",
    "جسون_5_كيت_جسون_5_بارسير_بريفياوس": "json5kit.Json5Parser.previous",
    "جسون_5_كيت_جسون_5_بارسير_طابق_التالي": "json5kit.Json5Parser.match_next",
    "جسون_5_كيت_فيسيتور_تكرار_تشيلد_نوديس": "json5kit.visitor.iter_child_nodes",
    "جسون_5_كيت_فيسيتور_جسون_5_ترانسفورم_خطأ": "json5kit.visitor.Json5TransformError",
    "جسون_5_كيت_فيسيتور_جسون_5_ترانسفورمير": "json5kit.visitor.Json5Transformer",
    "جسون_5_كيت_فيسيتور_جسون_5_ترانسفورمير_جينيريك_فيسيت": "json5kit.visitor.Json5Transformer.generic_visit",
    "جسون_5_كيت_فيسيتور_جسون_5_ترانسفورمير_فيسيت": "json5kit.visitor.Json5Transformer.visit",
    "جسون_5_كيت_فيسيتور_جسون_5_فيسيتور": "json5kit.visitor.Json5Visitor",
    "جسون_5_كيت_فيسيتور_جسون_5_فيسيتور_أساس": "json5kit.visitor.Json5VisitorBase",
    "جسون_5_كيت_فيسيتور_جسون_5_فيسيتور_أساس_جينيريك_فيسيت": "json5kit.visitor.Json5VisitorBase.generic_visit",
    "جسون_5_كيت_فيسيتور_جسون_5_فيسيتور_أساس_فيسيت": "json5kit.visitor.Json5VisitorBase.visit",
    "جسون_5_كيت_فيسيتور_جسون_5_فيسيتور_جينيريك_فيسيت": "json5kit.visitor.Json5Visitor.generic_visit",
    "جسون_5_كيت_فيسيتور_جسون_5_فيسيتور_فيسيت": "json5kit.visitor.Json5Visitor.visit",
    "جسون_5_كيت_فيسيتور_والك": "json5kit.visitor.walk",
    "جسون_5_كيت_نوديس_جسون_5_اري": "json5kit.nodes.Json5Array",
    "جسون_5_كيت_نوديس_جسون_5_اري_إلى_جسون": "json5kit.nodes.Json5Array.to_json",
    "جسون_5_كيت_نوديس_جسون_5_اري_إلى_ساورك": "json5kit.nodes.Json5Array.to_source",
    "جسون_5_كيت_نوديس_جسون_5_بريميتيف": "json5kit.nodes.Json5Primitive",
    "جسون_5_كيت_نوديس_جسون_5_بريميتيف_إلى_جسون": "json5kit.nodes.Json5Primitive.to_json",
    "جسون_5_كيت_نوديس_جسون_5_بريميتيف_إلى_ساورك": "json5kit.nodes.Json5Primitive.to_source",
    "جسون_5_كيت_نوديس_جسون_5_بريميتيف_ريبلاك": "json5kit.nodes.Json5Primitive.replace",
    "جسون_5_كيت_نوديس_جسون_5_بولين": "json5kit.nodes.Json5Boolean",
    "جسون_5_كيت_نوديس_جسون_5_تريفيا": "json5kit.nodes.Json5Trivia",
    "جسون_5_كيت_نوديس_جسون_5_تريفيا_إلى_جسون": "json5kit.nodes.Json5Trivia.to_json",
    "جسون_5_كيت_نوديس_جسون_5_تريفيا_إلى_ساورك": "json5kit.nodes.Json5Trivia.to_source",
    "جسون_5_كيت_نوديس_جسون_5_رقم": "json5kit.nodes.Json5Number",
    "جسون_5_كيت_نوديس_جسون_5_فاصلة": "json5kit.nodes.Json5Comma",
    "جسون_5_كيت_نوديس_جسون_5_كومينت": "json5kit.nodes.Json5Comment",
    "جسون_5_كيت_نوديس_جسون_5_كونتينير": "json5kit.nodes.Json5Container",
    "جسون_5_كيت_نوديس_جسون_5_كونتينير_إلى_جسون": "json5kit.nodes.Json5Container.to_json",
    "جسون_5_كيت_نوديس_جسون_5_كونتينير_إلى_ساورك": "json5kit.nodes.Json5Container.to_source",
    "جسون_5_كيت_نوديس_جسون_5_مفتاح": "json5kit.nodes.Json5Key",
    "جسون_5_كيت_نوديس_جسون_5_مفتاح_إلى_جسون": "json5kit.nodes.Json5Key.to_json",
    "جسون_5_كيت_نوديس_جسون_5_مفتاح_إلى_ساورك": "json5kit.nodes.Json5Key.to_source",
    "جسون_5_كيت_نوديس_جسون_5_ملف": "json5kit.nodes.Json5File",
    "جسون_5_كيت_نوديس_جسون_5_ملف_إلى_جسون": "json5kit.nodes.Json5File.to_json",
    "جسون_5_كيت_نوديس_جسون_5_ملف_إلى_ساورك": "json5kit.nodes.Json5File.to_source",
    "جسون_5_كيت_نوديس_جسون_5_نص": "json5kit.nodes.Json5String",
    "جسون_5_كيت_نوديس_جسون_5_نص_إلى_جسون": "json5kit.nodes.Json5String.to_json",
    "جسون_5_كيت_نوديس_جسون_5_نود": "json5kit.nodes.Json5Node",
    "جسون_5_كيت_نوديس_جسون_5_نود_إلى_جسون": "json5kit.nodes.Json5Node.to_json",
    "جسون_5_كيت_نوديس_جسون_5_نود_إلى_ساورك": "json5kit.nodes.Json5Node.to_source",
    "جسون_5_كيت_نوديس_جسون_5_نول": "json5kit.nodes.Json5Null",
    "جسون_5_كيت_نوديس_جسون_5_نيولين": "json5kit.nodes.Json5Newline",
    "جسون_5_كيت_نوديس_جسون_5_وبجيكت": "json5kit.nodes.Json5Object",
    "جسون_5_كيت_نوديس_جسون_5_وبجيكت_إلى_جسون": "json5kit.nodes.Json5Object.to_json",
    "جسون_5_كيت_نوديس_جسون_5_وبجيكت_إلى_ساورك": "json5kit.nodes.Json5Object.to_source",
    "جسون_5_كيت_نوديس_جسون_5_وهيتيسباك": "json5kit.nodes.Json5Whitespace",
    "جسون_5_كيت_نوديس_جسون_5_يدينتيفير": "json5kit.nodes.Json5Identifier",
    "جسون_5_كيت_نوديس_جسون_5_يدينتيفير_إلى_جسون": "json5kit.nodes.Json5Identifier.to_json",
}

JSON5KIT_CONSTS = {
    "جسون_5_كيت_نوديس_TYPE_تشيكينج": "json5kit.nodes.TYPE_CHECKING",
}

IMPORT_MODULES = ['json5kit', 'json5kit.nodes', 'json5kit.visitor']
IMPORT_CHECK = r"(?<![\w.])(?:json5kit)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

JSON5KIT_HELP = [
    "# json5kit - مكتبة json5kit للغة APL",
]

_JSON5KIT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _json5kit_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in JSON5KIT_CONSTS:
        return JSON5KIT_CONSTS[word]
    if word in JSON5KIT_FUNCS:
        return JSON5KIT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def JSON5KIT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _JSON5KIT_TOKEN.sub(_json5kit_replace, text)
