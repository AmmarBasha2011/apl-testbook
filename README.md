Last updated: 2026-12-07

# مكتبة testbook للغة APL

مكتبة testbook للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `testbook`.

## التثبيت

```
عمار مكتبة تحميل testbook
```

أو من داخل مشروعك:

```apl
استورد testbook
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `testbook`، فلازم تكون متسطبة:

```
pip install testbook
```

## الكلمات اللي بتضيفها

**41 عنصراً عربياً** (الدوال: 41، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `تيستبوك_ترانسلاتورس_بيثون_ترانسلاتور` | `testbook.translators.PythonTranslator` | دالة |
| `تيستبوك_ترانسلاتورس_بيثون_ترانسلاتور_ترانسلات_صف` | `testbook.translators.PythonTranslator.translate_tuple` | دالة |
| `تيستبوك_ترانسلاتورس_بيثون_ترانسلاتور_ترانسلات_عشري` | `testbook.translators.PythonTranslator.translate_float` | دالة |
| `تيستبوك_ترانسلاتورس_بيثون_ترانسلاتور_ترانسلات_قائمة` | `testbook.translators.PythonTranslator.translate_list` | دالة |
| `تيستبوك_ترانسلاتورس_بيثون_ترانسلاتور_ترانسلات_قاموس` | `testbook.translators.PythonTranslator.translate_dict` | دالة |
| `تيستبوك_ترانسلاتورس_بيثون_ترانسلاتور_ترانسلات_منطقي` | `testbook.translators.PythonTranslator.translate_bool` | دالة |
| `تيستبوك_ترانسلاتورس_ترانسلاتور` | `testbook.translators.Translator` | دالة |
| `تيستبوك_ترانسلاتورس_ترانسلاتور_اسيجن` | `testbook.translators.Translator.assign` | دالة |
| `تيستبوك_ترانسلاتورس_ترانسلاتور_ترانسلات` | `testbook.translators.Translator.translate` | دالة |
| `تيستبوك_ترانسلاتورس_ترانسلاتور_ترانسلات_راو_نص` | `testbook.translators.Translator.translate_raw_str` | دالة |
| `تيستبوك_ترانسلاتورس_ترانسلاتور_ترانسلات_صحيح` | `testbook.translators.Translator.translate_int` | دالة |
| `تيستبوك_ترانسلاتورس_ترانسلاتور_ترانسلات_عشري` | `testbook.translators.Translator.translate_float` | دالة |
| `تيستبوك_ترانسلاتورس_ترانسلاتور_ترانسلات_قائمة` | `testbook.translators.Translator.translate_list` | دالة |
| `تيستبوك_ترانسلاتورس_ترانسلاتور_ترانسلات_قاموس` | `testbook.translators.Translator.translate_dict` | دالة |
| `تيستبوك_ترانسلاتورس_ترانسلاتور_ترانسلات_لاشيء` | `testbook.translators.Translator.translate_none` | دالة |
| `تيستبوك_ترانسلاتورس_ترانسلاتور_ترانسلات_منطقي` | `testbook.translators.Translator.translate_bool` | دالة |
| `تيستبوك_ترانسلاتورس_ترانسلاتور_ترانسلات_نص` | `testbook.translators.Translator.translate_str` | دالة |
| `تيستبوك_ترانسلاتورس_ترانسلاتور_ترانسلات_يسكابيد_نص` | `testbook.translators.Translator.translate_escaped_str` | دالة |
| `تيستبوك_ترانسلاتورس_ترانسلاتور_كومينت` | `testbook.translators.Translator.comment` | دالة |
| `تيستبوك_تيستبوكنود_تيستبوك_نود` | `testbook.testbooknode.TestbookNode` | دالة |
| `تيستبوك_ريفيرينك_تيستبوك_وبجيكت_ريفيرينك` | `testbook.reference.TestbookObjectReference` | دالة |
| `تيستبوك_ريفيرينك_تيستبوك_وبجيكت_ريفيرينك_ريسولف` | `testbook.reference.TestbookObjectReference.resolve` | دالة |
| `تيستبوك_كلينت_تيستبوك_نوتيبوك_كلينت` | `testbook.client.TestbookNotebookClient` | دالة |
| `تيستبوك_كلينت_تيستبوك_نوتيبوك_كلينت_باتش` | `testbook.client.TestbookNotebookClient.patch` | دالة |
| `تيستبوك_كلينت_تيستبوك_نوتيبوك_كلينت_باتش_قاموس` | `testbook.client.TestbookNotebookClient.patch_dict` | دالة |
| `تيستبوك_كلينت_تيستبوك_نوتيبوك_كلينت_جلب` | `testbook.client.TestbookNotebookClient.get` | دالة |
| `تيستبوك_كلينت_تيستبوك_نوتيبوك_كلينت_ريف` | `testbook.client.TestbookNotebookClient.ref` | دالة |
| `تيستبوك_كلينت_تيستبوك_نوتيبوك_كلينت_سيل_اوتبوت_نص` | `testbook.client.TestbookNotebookClient.cell_output_text` | دالة |
| `تيستبوك_كلينت_تيستبوك_نوتيبوك_كلينت_سيل_يكسيكوت_نتيجة` | `testbook.client.TestbookNotebookClient.cell_execute_result` | دالة |
| `تيستبوك_كلينت_تيستبوك_نوتيبوك_كلينت_قيمة` | `testbook.client.TestbookNotebookClient.value` | دالة |
| `تيستبوك_كلينت_تيستبوك_نوتيبوك_كلينت_يكسيكوت` | `testbook.client.TestbookNotebookClient.execute` | دالة |
| `تيستبوك_كلينت_تيستبوك_نوتيبوك_كلينت_يكسيكوت_سيل` | `testbook.client.TestbookNotebookClient.execute_cell` | دالة |
| `تيستبوك_كلينت_تيستبوك_نوتيبوك_كلينت_ينجيكت` | `testbook.client.TestbookNotebookClient.inject` | دالة |
| `تيستبوك_وتيلس_عشوائي_فارنام` | `testbook.utils.random_varname` | دالة |
| `تيستبوك_وتيلس_كل_سوبكلاسيس` | `testbook.utils.all_subclasses` | دالة |
| `تيستبوك_يكسيبتيونس_تيستبوك_اتريبوت_خطأ` | `testbook.exceptions.TestbookAttributeError` | دالة |
| `تيستبوك_يكسيبتيونس_تيستبوك_خطأ` | `testbook.exceptions.TestbookError` | دالة |
| `تيستبوك_يكسيبتيونس_تيستبوك_رونتيم_خطأ` | `testbook.exceptions.TestbookRuntimeError` | دالة |
| `تيستبوك_يكسيبتيونس_تيستبوك_سيرياليز_خطأ` | `testbook.exceptions.TestbookSerializeError` | دالة |
| `تيستبوك_يكسيبتيونس_تيستبوك_سيل_تاج_نوت_فاوند_خطأ` | `testbook.exceptions.TestbookCellTagNotFoundError` | دالة |
| `تيستبوك_يكسيبتيونس_تيستبوك_يكسيكوت_نتيجة_نوت_فاوند_خطأ` | `testbook.exceptions.TestbookExecuteResultNotFoundError` | دالة |
