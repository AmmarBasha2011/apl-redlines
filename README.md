Last updated: 2026-12-06

# مكتبة redlines للغة APL

مكتبة redlines للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `redlines`.

## التثبيت

```
عمار مكتبة تحميل redlines
```

أو من داخل مشروعك:

```apl
استورد redlines
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `redlines`، فلازم تكون متسطبة:

```
pip install redlines
```

## الكلمات اللي بتضيفها

**45 عنصراً عربياً** (الدوال: 29، الثوابت: 16).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ريدلينيس_بدف_PDF_باج` | `redlines.pdf.PDFPage` | دالة |
| `ريدلينيس_بدف_PDF_ملف` | `redlines.pdf.PDFFile` | دالة |
| `ريدلينيس_بروسيسور_إحصاءات` | `redlines.processor.Stats` | دالة |
| `ريدلينيس_بروسيسور_توكينيز_نص` | `redlines.processor.tokenize_text` | دالة |
| `ريدلينيس_بروسيسور_ديف_وبيراتيون` | `redlines.processor.DiffOperation` | دالة |
| `ريدلينيس_بروسيسور_ريدلين` | `redlines.processor.Redline` | دالة |
| `ريدلينيس_بروسيسور_ريدلينيس_بروسيسور` | `redlines.processor.RedlinesProcessor` | دالة |
| `ريدلينيس_بروسيسور_ريدلينيس_بروسيسور_بروسيس` | `redlines.processor.RedlinesProcessor.process` | دالة |
| `ريدلينيس_بروسيسور_قسّم_باراجرافس` | `redlines.processor.split_paragraphs` | دالة |
| `ريدلينيس_بروسيسور_كامل_دوكومينت_بروسيسور` | `redlines.processor.WholeDocumentProcessor` | دالة |
| `ريدلينيس_بروسيسور_كامل_دوكومينت_بروسيسور_بروسيس` | `redlines.processor.WholeDocumentProcessor.process` | دالة |
| `ريدلينيس_بروسيسور_كونكاتينات_باراجرافس_اند_أضف_تشر_182` | `redlines.processor.concatenate_paragraphs_and_add_chr_182` | دالة |
| `ريدلينيس_بروسيسور_كونكاتينات_سينتينسيس_اند_أضف_تشر_182` | `redlines.processor.concatenate_sentences_and_add_chr_182` | دالة |
| `ريدلينيس_بروسيسور_مقطع` | `redlines.processor.Chunk` | دالة |
| `ريدلينيس_بروسيسور_نوبونكت_بروسيسور` | `redlines.processor.NupunktProcessor` | دالة |
| `ريدلينيس_بروسيسور_نوبونكت_بروسيسور_بروسيس` | `redlines.processor.NupunktProcessor.process` | دالة |
| `ريدلينيس_دوكومينت_بلين_نص_ملف` | `redlines.document.PlainTextFile` | دالة |
| `ريدلينيس_دوكومينت_دوكومينت` | `redlines.document.Document` | دالة |
| `ريدلينيس_ريدلينيس_اربط_يكوال_توكينس` | `redlines.redlines.join_equal_tokens` | دالة |
| `ريدلينيس_ريدلينيس_تريلينج_وهيتيسباك` | `redlines.redlines.trailing_whitespace` | دالة |
| `ريدلينيس_ريدلينيس_ريدلينيس` | `redlines.redlines.Redlines` | دالة |
| `ريدلينيس_ريدلينيس_ريدلينيس_إحصاءات` | `redlines.redlines.Redlines.stats` | دالة |
| `ريدلينيس_ريدلينيس_ريدلينيس_اوتبوت_جسون` | `redlines.redlines.Redlines.output_json` | دالة |
| `ريدلينيس_ريدلينيس_ريدلينيس_جلب_تشانجيس` | `redlines.redlines.Redlines.get_changes` | دالة |
| `ريدلينيس_ريدلينيس_ريدلينيس_خيارات` | `redlines.redlines.RedlinesOptions` | دالة |
| `ريدلينيس_ريدلينيس_ريدلينيس_كومبار` | `redlines.redlines.Redlines.compare` | دالة |
| `ريدلينيس_كلي_برينت_ينترو` | `redlines.cli.print_intro` | دالة |
| `ريدلينيس_ينومس_اوتبوت_نوع` | `redlines.enums.OutputType` | دالة |
| `ريدلينيس_ينومس_ماركدون_ستيل` | `redlines.enums.MarkdownStyle` | دالة |
| `ريدلينيس_PDF_افيلابل` | `redlines.PDF_AVAILABLE` | ثابت |
| `ريدلينيس_بدف_PDF_افيلابل` | `redlines.pdf.PDF_AVAILABLE` | ثابت |
| `ريدلينيس_بروسيسور_TYPE_تشيكينج` | `redlines.processor.TYPE_CHECKING` | ثابت |
| `ريدلينيس_بروسيسور_باراجراف_ماركير` | `redlines.processor.PARAGRAPH_MARKER` | ثابت |
| `ريدلينيس_بروسيسور_سينتينك_ماركير` | `redlines.processor.SENTENCE_MARKER` | ثابت |
| `ريدلينيس_بروسيسور_ليفينشتين_افيلابل` | `redlines.processor.LEVENSHTEIN_AVAILABLE` | ثابت |
| `ريدلينيس_بروسيسور_نوبونكت_افيلابل` | `redlines.processor.NUPUNKT_AVAILABLE` | ثابت |
| `ريدلينيس_ريدلينيس_سينتينك_ماركير` | `redlines.redlines.SENTENCE_MARKER` | ثابت |
| `ريدلينيس_ينومس_اوتبوت_نوع_RICH` | `redlines.enums.OutputType.RICH` | ثابت |
| `ريدلينيس_ينومس_اوتبوت_نوع_ماركدون` | `redlines.enums.OutputType.MARKDOWN` | ثابت |
| `ريدلينيس_ينومس_ماركدون_ستيل_GHFM` | `redlines.enums.MarkdownStyle.GHFM` | ثابت |
| `ريدلينيس_ينومس_ماركدون_ستيل_NONE` | `redlines.enums.MarkdownStyle.NONE` | ثابت |
| `ريدلينيس_ينومس_ماركدون_ستيل_RED` | `redlines.enums.MarkdownStyle.RED` | ثابت |
| `ريدلينيس_ينومس_ماركدون_ستيل_RED_GREEN` | `redlines.enums.MarkdownStyle.RED_GREEN` | ثابت |
| `ريدلينيس_ينومس_ماركدون_ستيل_بكود` | `redlines.enums.MarkdownStyle.BBCODE` | ثابت |
| `ريدلينيس_ينومس_ماركدون_ستيل_ستريمليت` | `redlines.enums.MarkdownStyle.STREAMLIT` | ثابت |
