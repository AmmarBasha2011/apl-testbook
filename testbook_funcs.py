"""مولّد تلقائياً — مكتبة testbook لـ APL.

مكتبة testbook للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية testbook، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TESTBOOK_FUNCS = {
    "تيستبوك_ترانسلاتورس_بيثون_ترانسلاتور": "testbook.translators.PythonTranslator",
    "تيستبوك_ترانسلاتورس_بيثون_ترانسلاتور_ترانسلات_صف": "testbook.translators.PythonTranslator.translate_tuple",
    "تيستبوك_ترانسلاتورس_بيثون_ترانسلاتور_ترانسلات_عشري": "testbook.translators.PythonTranslator.translate_float",
    "تيستبوك_ترانسلاتورس_بيثون_ترانسلاتور_ترانسلات_قائمة": "testbook.translators.PythonTranslator.translate_list",
    "تيستبوك_ترانسلاتورس_بيثون_ترانسلاتور_ترانسلات_قاموس": "testbook.translators.PythonTranslator.translate_dict",
    "تيستبوك_ترانسلاتورس_بيثون_ترانسلاتور_ترانسلات_منطقي": "testbook.translators.PythonTranslator.translate_bool",
    "تيستبوك_ترانسلاتورس_ترانسلاتور": "testbook.translators.Translator",
    "تيستبوك_ترانسلاتورس_ترانسلاتور_اسيجن": "testbook.translators.Translator.assign",
    "تيستبوك_ترانسلاتورس_ترانسلاتور_ترانسلات": "testbook.translators.Translator.translate",
    "تيستبوك_ترانسلاتورس_ترانسلاتور_ترانسلات_راو_نص": "testbook.translators.Translator.translate_raw_str",
    "تيستبوك_ترانسلاتورس_ترانسلاتور_ترانسلات_صحيح": "testbook.translators.Translator.translate_int",
    "تيستبوك_ترانسلاتورس_ترانسلاتور_ترانسلات_عشري": "testbook.translators.Translator.translate_float",
    "تيستبوك_ترانسلاتورس_ترانسلاتور_ترانسلات_قائمة": "testbook.translators.Translator.translate_list",
    "تيستبوك_ترانسلاتورس_ترانسلاتور_ترانسلات_قاموس": "testbook.translators.Translator.translate_dict",
    "تيستبوك_ترانسلاتورس_ترانسلاتور_ترانسلات_لاشيء": "testbook.translators.Translator.translate_none",
    "تيستبوك_ترانسلاتورس_ترانسلاتور_ترانسلات_منطقي": "testbook.translators.Translator.translate_bool",
    "تيستبوك_ترانسلاتورس_ترانسلاتور_ترانسلات_نص": "testbook.translators.Translator.translate_str",
    "تيستبوك_ترانسلاتورس_ترانسلاتور_ترانسلات_يسكابيد_نص": "testbook.translators.Translator.translate_escaped_str",
    "تيستبوك_ترانسلاتورس_ترانسلاتور_كومينت": "testbook.translators.Translator.comment",
    "تيستبوك_تيستبوكنود_تيستبوك_نود": "testbook.testbooknode.TestbookNode",
    "تيستبوك_ريفيرينك_تيستبوك_وبجيكت_ريفيرينك": "testbook.reference.TestbookObjectReference",
    "تيستبوك_ريفيرينك_تيستبوك_وبجيكت_ريفيرينك_ريسولف": "testbook.reference.TestbookObjectReference.resolve",
    "تيستبوك_كلينت_تيستبوك_نوتيبوك_كلينت": "testbook.client.TestbookNotebookClient",
    "تيستبوك_كلينت_تيستبوك_نوتيبوك_كلينت_باتش": "testbook.client.TestbookNotebookClient.patch",
    "تيستبوك_كلينت_تيستبوك_نوتيبوك_كلينت_باتش_قاموس": "testbook.client.TestbookNotebookClient.patch_dict",
    "تيستبوك_كلينت_تيستبوك_نوتيبوك_كلينت_جلب": "testbook.client.TestbookNotebookClient.get",
    "تيستبوك_كلينت_تيستبوك_نوتيبوك_كلينت_ريف": "testbook.client.TestbookNotebookClient.ref",
    "تيستبوك_كلينت_تيستبوك_نوتيبوك_كلينت_سيل_اوتبوت_نص": "testbook.client.TestbookNotebookClient.cell_output_text",
    "تيستبوك_كلينت_تيستبوك_نوتيبوك_كلينت_سيل_يكسيكوت_نتيجة": "testbook.client.TestbookNotebookClient.cell_execute_result",
    "تيستبوك_كلينت_تيستبوك_نوتيبوك_كلينت_قيمة": "testbook.client.TestbookNotebookClient.value",
    "تيستبوك_كلينت_تيستبوك_نوتيبوك_كلينت_يكسيكوت": "testbook.client.TestbookNotebookClient.execute",
    "تيستبوك_كلينت_تيستبوك_نوتيبوك_كلينت_يكسيكوت_سيل": "testbook.client.TestbookNotebookClient.execute_cell",
    "تيستبوك_كلينت_تيستبوك_نوتيبوك_كلينت_ينجيكت": "testbook.client.TestbookNotebookClient.inject",
    "تيستبوك_وتيلس_عشوائي_فارنام": "testbook.utils.random_varname",
    "تيستبوك_وتيلس_كل_سوبكلاسيس": "testbook.utils.all_subclasses",
    "تيستبوك_يكسيبتيونس_تيستبوك_اتريبوت_خطأ": "testbook.exceptions.TestbookAttributeError",
    "تيستبوك_يكسيبتيونس_تيستبوك_خطأ": "testbook.exceptions.TestbookError",
    "تيستبوك_يكسيبتيونس_تيستبوك_رونتيم_خطأ": "testbook.exceptions.TestbookRuntimeError",
    "تيستبوك_يكسيبتيونس_تيستبوك_سيرياليز_خطأ": "testbook.exceptions.TestbookSerializeError",
    "تيستبوك_يكسيبتيونس_تيستبوك_سيل_تاج_نوت_فاوند_خطأ": "testbook.exceptions.TestbookCellTagNotFoundError",
    "تيستبوك_يكسيبتيونس_تيستبوك_يكسيكوت_نتيجة_نوت_فاوند_خطأ": "testbook.exceptions.TestbookExecuteResultNotFoundError",
}

TESTBOOK_CONSTS = {
}

IMPORT_MODULES = ['testbook', 'testbook.client', 'testbook.exceptions', 'testbook.reference', 'testbook.testbook', 'testbook.testbooknode', 'testbook.translators', 'testbook.utils']
IMPORT_CHECK = r"(?<![\w.])(?:testbook)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TESTBOOK_HELP = [
    "# testbook - مكتبة testbook للغة APL",
]

_TESTBOOK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _testbook_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TESTBOOK_CONSTS:
        return TESTBOOK_CONSTS[word]
    if word in TESTBOOK_FUNCS:
        return TESTBOOK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TESTBOOK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TESTBOOK_TOKEN.sub(_testbook_replace, text)
