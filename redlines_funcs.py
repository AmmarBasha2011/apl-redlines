"""مولّد تلقائياً — مكتبة redlines لـ APL.

مكتبة redlines للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية redlines، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

REDLINES_FUNCS = {
    "ريدلينيس_بدف_PDF_باج": "redlines.pdf.PDFPage",
    "ريدلينيس_بدف_PDF_ملف": "redlines.pdf.PDFFile",
    "ريدلينيس_بروسيسور_إحصاءات": "redlines.processor.Stats",
    "ريدلينيس_بروسيسور_توكينيز_نص": "redlines.processor.tokenize_text",
    "ريدلينيس_بروسيسور_ديف_وبيراتيون": "redlines.processor.DiffOperation",
    "ريدلينيس_بروسيسور_ريدلين": "redlines.processor.Redline",
    "ريدلينيس_بروسيسور_ريدلينيس_بروسيسور": "redlines.processor.RedlinesProcessor",
    "ريدلينيس_بروسيسور_ريدلينيس_بروسيسور_بروسيس": "redlines.processor.RedlinesProcessor.process",
    "ريدلينيس_بروسيسور_قسّم_باراجرافس": "redlines.processor.split_paragraphs",
    "ريدلينيس_بروسيسور_كامل_دوكومينت_بروسيسور": "redlines.processor.WholeDocumentProcessor",
    "ريدلينيس_بروسيسور_كامل_دوكومينت_بروسيسور_بروسيس": "redlines.processor.WholeDocumentProcessor.process",
    "ريدلينيس_بروسيسور_كونكاتينات_باراجرافس_اند_أضف_تشر_182": "redlines.processor.concatenate_paragraphs_and_add_chr_182",
    "ريدلينيس_بروسيسور_كونكاتينات_سينتينسيس_اند_أضف_تشر_182": "redlines.processor.concatenate_sentences_and_add_chr_182",
    "ريدلينيس_بروسيسور_مقطع": "redlines.processor.Chunk",
    "ريدلينيس_بروسيسور_نوبونكت_بروسيسور": "redlines.processor.NupunktProcessor",
    "ريدلينيس_بروسيسور_نوبونكت_بروسيسور_بروسيس": "redlines.processor.NupunktProcessor.process",
    "ريدلينيس_دوكومينت_بلين_نص_ملف": "redlines.document.PlainTextFile",
    "ريدلينيس_دوكومينت_دوكومينت": "redlines.document.Document",
    "ريدلينيس_ريدلينيس_اربط_يكوال_توكينس": "redlines.redlines.join_equal_tokens",
    "ريدلينيس_ريدلينيس_تريلينج_وهيتيسباك": "redlines.redlines.trailing_whitespace",
    "ريدلينيس_ريدلينيس_ريدلينيس": "redlines.redlines.Redlines",
    "ريدلينيس_ريدلينيس_ريدلينيس_إحصاءات": "redlines.redlines.Redlines.stats",
    "ريدلينيس_ريدلينيس_ريدلينيس_اوتبوت_جسون": "redlines.redlines.Redlines.output_json",
    "ريدلينيس_ريدلينيس_ريدلينيس_جلب_تشانجيس": "redlines.redlines.Redlines.get_changes",
    "ريدلينيس_ريدلينيس_ريدلينيس_خيارات": "redlines.redlines.RedlinesOptions",
    "ريدلينيس_ريدلينيس_ريدلينيس_كومبار": "redlines.redlines.Redlines.compare",
    "ريدلينيس_كلي_برينت_ينترو": "redlines.cli.print_intro",
    "ريدلينيس_ينومس_اوتبوت_نوع": "redlines.enums.OutputType",
    "ريدلينيس_ينومس_ماركدون_ستيل": "redlines.enums.MarkdownStyle",
}

REDLINES_CONSTS = {
    "ريدلينيس_PDF_افيلابل": "redlines.PDF_AVAILABLE",
    "ريدلينيس_بدف_PDF_افيلابل": "redlines.pdf.PDF_AVAILABLE",
    "ريدلينيس_بروسيسور_TYPE_تشيكينج": "redlines.processor.TYPE_CHECKING",
    "ريدلينيس_بروسيسور_باراجراف_ماركير": "redlines.processor.PARAGRAPH_MARKER",
    "ريدلينيس_بروسيسور_سينتينك_ماركير": "redlines.processor.SENTENCE_MARKER",
    "ريدلينيس_بروسيسور_ليفينشتين_افيلابل": "redlines.processor.LEVENSHTEIN_AVAILABLE",
    "ريدلينيس_بروسيسور_نوبونكت_افيلابل": "redlines.processor.NUPUNKT_AVAILABLE",
    "ريدلينيس_ريدلينيس_سينتينك_ماركير": "redlines.redlines.SENTENCE_MARKER",
    "ريدلينيس_ينومس_اوتبوت_نوع_RICH": "redlines.enums.OutputType.RICH",
    "ريدلينيس_ينومس_اوتبوت_نوع_ماركدون": "redlines.enums.OutputType.MARKDOWN",
    "ريدلينيس_ينومس_ماركدون_ستيل_GHFM": "redlines.enums.MarkdownStyle.GHFM",
    "ريدلينيس_ينومس_ماركدون_ستيل_NONE": "redlines.enums.MarkdownStyle.NONE",
    "ريدلينيس_ينومس_ماركدون_ستيل_RED": "redlines.enums.MarkdownStyle.RED",
    "ريدلينيس_ينومس_ماركدون_ستيل_RED_GREEN": "redlines.enums.MarkdownStyle.RED_GREEN",
    "ريدلينيس_ينومس_ماركدون_ستيل_بكود": "redlines.enums.MarkdownStyle.BBCODE",
    "ريدلينيس_ينومس_ماركدون_ستيل_ستريمليت": "redlines.enums.MarkdownStyle.STREAMLIT",
}

IMPORT_MODULES = ['redlines', 'redlines.cli', 'redlines.document', 'redlines.enums', 'redlines.pdf', 'redlines.processor', 'redlines.redlines']
IMPORT_CHECK = r"(?<![\w.])(?:redlines)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

REDLINES_HELP = [
    "# redlines - مكتبة redlines للغة APL",
]

_REDLINES_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _redlines_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in REDLINES_CONSTS:
        return REDLINES_CONSTS[word]
    if word in REDLINES_FUNCS:
        return REDLINES_FUNCS[word] + (open_paren or "")
    return match.group(0)


def REDLINES_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _REDLINES_TOKEN.sub(_redlines_replace, text)
