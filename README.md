# مكتبة json5kit للغة APL

مكتبة json5kit للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `json5kit`.

## التثبيت

```
عمار مكتبة تحميل json5kit
```

أو من داخل مشروعك:

```apl
استورد json5kit
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `json5kit`، فلازم تكون متسطبة:

```
pip install json5kit
```

## الكلمات اللي بتضيفها

**71 عنصراً عربياً** (الدوال: 70، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `جسون_5_كيت_بارس` | `json5kit.parse` | دالة |
| `جسون_5_كيت_جسون_5_بارس_خطأ` | `json5kit.Json5ParseError` | دالة |
| `جسون_5_كيت_جسون_5_بارسير` | `json5kit.Json5Parser` | دالة |
| `جسون_5_كيت_جسون_5_بارسير_ادفانك` | `json5kit.Json5Parser.advance` | دالة |
| `جسون_5_كيت_جسون_5_بارسير_استهلك` | `json5kit.Json5Parser.consume` | دالة |
| `جسون_5_كيت_جسون_5_بارسير_اطّلع` | `json5kit.Json5Parser.peek` | دالة |
| `جسون_5_كيت_جسون_5_بارسير_اطّلع_التالي` | `json5kit.Json5Parser.peek_next` | دالة |
| `جسون_5_كيت_جسون_5_بارسير_اطّلع_نون_وهيتيسباك` | `json5kit.Json5Parser.peek_non_whitespace` | دالة |
| `جسون_5_كيت_جسون_5_بارسير_اقرأ_حرف` | `json5kit.Json5Parser.read_char` | دالة |
| `جسون_5_كيت_جسون_5_بارسير_بارس` | `json5kit.Json5Parser.parse` | دالة |
| `جسون_5_كيت_جسون_5_بارسير_بارس_اري` | `json5kit.Json5Parser.parse_array` | دالة |
| `جسون_5_كيت_جسون_5_بارسير_بارس_اري_ميمبير` | `json5kit.Json5Parser.parse_array_member` | دالة |
| `جسون_5_كيت_جسون_5_بارسير_بارس_بريميتيف` | `json5kit.Json5Parser.parse_primitive` | دالة |
| `جسون_5_كيت_جسون_5_بارسير_بارس_تريفيا` | `json5kit.Json5Parser.parse_trivia` | دالة |
| `جسون_5_كيت_جسون_5_بارسير_بارس_رقم` | `json5kit.Json5Parser.parse_number` | دالة |
| `جسون_5_كيت_جسون_5_بارسير_بارس_نص` | `json5kit.Json5Parser.parse_string` | دالة |
| `جسون_5_كيت_جسون_5_بارسير_بارس_نود` | `json5kit.Json5Parser.parse_node` | دالة |
| `جسون_5_كيت_جسون_5_بارسير_بارس_وبجيكت` | `json5kit.Json5Parser.parse_object` | دالة |
| `جسون_5_كيت_جسون_5_بارسير_بارس_وبجيكت_ينتري` | `json5kit.Json5Parser.parse_object_entry` | دالة |
| `جسون_5_كيت_جسون_5_بارسير_بارس_يدينتيفير` | `json5kit.Json5Parser.parse_identifier` | دالة |
| `جسون_5_كيت_جسون_5_بارسير_بريفياوس` | `json5kit.Json5Parser.previous` | دالة |
| `جسون_5_كيت_جسون_5_بارسير_طابق_التالي` | `json5kit.Json5Parser.match_next` | دالة |
| `جسون_5_كيت_فيسيتور_تكرار_تشيلد_نوديس` | `json5kit.visitor.iter_child_nodes` | دالة |
| `جسون_5_كيت_فيسيتور_جسون_5_ترانسفورم_خطأ` | `json5kit.visitor.Json5TransformError` | دالة |
| `جسون_5_كيت_فيسيتور_جسون_5_ترانسفورمير` | `json5kit.visitor.Json5Transformer` | دالة |
| `جسون_5_كيت_فيسيتور_جسون_5_ترانسفورمير_جينيريك_فيسيت` | `json5kit.visitor.Json5Transformer.generic_visit` | دالة |
| `جسون_5_كيت_فيسيتور_جسون_5_ترانسفورمير_فيسيت` | `json5kit.visitor.Json5Transformer.visit` | دالة |
| `جسون_5_كيت_فيسيتور_جسون_5_فيسيتور` | `json5kit.visitor.Json5Visitor` | دالة |
| `جسون_5_كيت_فيسيتور_جسون_5_فيسيتور_أساس` | `json5kit.visitor.Json5VisitorBase` | دالة |
| `جسون_5_كيت_فيسيتور_جسون_5_فيسيتور_أساس_جينيريك_فيسيت` | `json5kit.visitor.Json5VisitorBase.generic_visit` | دالة |
| `جسون_5_كيت_فيسيتور_جسون_5_فيسيتور_أساس_فيسيت` | `json5kit.visitor.Json5VisitorBase.visit` | دالة |
| `جسون_5_كيت_فيسيتور_جسون_5_فيسيتور_جينيريك_فيسيت` | `json5kit.visitor.Json5Visitor.generic_visit` | دالة |
| `جسون_5_كيت_فيسيتور_جسون_5_فيسيتور_فيسيت` | `json5kit.visitor.Json5Visitor.visit` | دالة |
| `جسون_5_كيت_فيسيتور_والك` | `json5kit.visitor.walk` | دالة |
| `جسون_5_كيت_نوديس_جسون_5_اري` | `json5kit.nodes.Json5Array` | دالة |
| `جسون_5_كيت_نوديس_جسون_5_اري_إلى_جسون` | `json5kit.nodes.Json5Array.to_json` | دالة |
| `جسون_5_كيت_نوديس_جسون_5_اري_إلى_ساورك` | `json5kit.nodes.Json5Array.to_source` | دالة |
| `جسون_5_كيت_نوديس_جسون_5_بريميتيف` | `json5kit.nodes.Json5Primitive` | دالة |
| `جسون_5_كيت_نوديس_جسون_5_بريميتيف_إلى_جسون` | `json5kit.nodes.Json5Primitive.to_json` | دالة |
| `جسون_5_كيت_نوديس_جسون_5_بريميتيف_إلى_ساورك` | `json5kit.nodes.Json5Primitive.to_source` | دالة |
| `جسون_5_كيت_نوديس_جسون_5_بريميتيف_ريبلاك` | `json5kit.nodes.Json5Primitive.replace` | دالة |
| `جسون_5_كيت_نوديس_جسون_5_بولين` | `json5kit.nodes.Json5Boolean` | دالة |
| `جسون_5_كيت_نوديس_جسون_5_تريفيا` | `json5kit.nodes.Json5Trivia` | دالة |
| `جسون_5_كيت_نوديس_جسون_5_تريفيا_إلى_جسون` | `json5kit.nodes.Json5Trivia.to_json` | دالة |
| `جسون_5_كيت_نوديس_جسون_5_تريفيا_إلى_ساورك` | `json5kit.nodes.Json5Trivia.to_source` | دالة |
| `جسون_5_كيت_نوديس_جسون_5_رقم` | `json5kit.nodes.Json5Number` | دالة |
| `جسون_5_كيت_نوديس_جسون_5_فاصلة` | `json5kit.nodes.Json5Comma` | دالة |
| `جسون_5_كيت_نوديس_جسون_5_كومينت` | `json5kit.nodes.Json5Comment` | دالة |
| `جسون_5_كيت_نوديس_جسون_5_كونتينير` | `json5kit.nodes.Json5Container` | دالة |
| `جسون_5_كيت_نوديس_جسون_5_كونتينير_إلى_جسون` | `json5kit.nodes.Json5Container.to_json` | دالة |
| `جسون_5_كيت_نوديس_جسون_5_كونتينير_إلى_ساورك` | `json5kit.nodes.Json5Container.to_source` | دالة |
| `جسون_5_كيت_نوديس_جسون_5_مفتاح` | `json5kit.nodes.Json5Key` | دالة |
| `جسون_5_كيت_نوديس_جسون_5_مفتاح_إلى_جسون` | `json5kit.nodes.Json5Key.to_json` | دالة |
| `جسون_5_كيت_نوديس_جسون_5_مفتاح_إلى_ساورك` | `json5kit.nodes.Json5Key.to_source` | دالة |
| `جسون_5_كيت_نوديس_جسون_5_ملف` | `json5kit.nodes.Json5File` | دالة |
| `جسون_5_كيت_نوديس_جسون_5_ملف_إلى_جسون` | `json5kit.nodes.Json5File.to_json` | دالة |
| `جسون_5_كيت_نوديس_جسون_5_ملف_إلى_ساورك` | `json5kit.nodes.Json5File.to_source` | دالة |
| `جسون_5_كيت_نوديس_جسون_5_نص` | `json5kit.nodes.Json5String` | دالة |
| `جسون_5_كيت_نوديس_جسون_5_نص_إلى_جسون` | `json5kit.nodes.Json5String.to_json` | دالة |
| `جسون_5_كيت_نوديس_جسون_5_نود` | `json5kit.nodes.Json5Node` | دالة |
| `جسون_5_كيت_نوديس_جسون_5_نود_إلى_جسون` | `json5kit.nodes.Json5Node.to_json` | دالة |
| `جسون_5_كيت_نوديس_جسون_5_نود_إلى_ساورك` | `json5kit.nodes.Json5Node.to_source` | دالة |
| `جسون_5_كيت_نوديس_جسون_5_نول` | `json5kit.nodes.Json5Null` | دالة |
| `جسون_5_كيت_نوديس_جسون_5_نيولين` | `json5kit.nodes.Json5Newline` | دالة |
| `جسون_5_كيت_نوديس_جسون_5_وبجيكت` | `json5kit.nodes.Json5Object` | دالة |
| `جسون_5_كيت_نوديس_جسون_5_وبجيكت_إلى_جسون` | `json5kit.nodes.Json5Object.to_json` | دالة |
| `جسون_5_كيت_نوديس_جسون_5_وبجيكت_إلى_ساورك` | `json5kit.nodes.Json5Object.to_source` | دالة |
| `جسون_5_كيت_نوديس_جسون_5_وهيتيسباك` | `json5kit.nodes.Json5Whitespace` | دالة |
| `جسون_5_كيت_نوديس_جسون_5_يدينتيفير` | `json5kit.nodes.Json5Identifier` | دالة |
| `جسون_5_كيت_نوديس_جسون_5_يدينتيفير_إلى_جسون` | `json5kit.nodes.Json5Identifier.to_json` | دالة |
| `جسون_5_كيت_نوديس_TYPE_تشيكينج` | `json5kit.nodes.TYPE_CHECKING` | ثابت |
