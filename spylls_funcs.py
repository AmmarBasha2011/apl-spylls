"""مولّد تلقائياً — مكتبة spylls لـ APL.

مكتبة spylls للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية spylls، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SPYLLS_FUNCS = {
    "سبيلس_هونسبيل_الجو_تباديل_بادتشار": "spylls.hunspell.algo.permutations.badchar",
    "سبيلس_هونسبيل_الجو_تباديل_بادتشاركي": "spylls.hunspell.algo.permutations.badcharkey",
    "سبيلس_هونسبيل_الجو_تباديل_توردس": "spylls.hunspell.algo.permutations.twowords",
    "سبيلس_هونسبيل_الجو_تباديل_داوبليتوتشارس": "spylls.hunspell.algo.permutations.doubletwochars",
    "سبيلس_هونسبيل_الجو_تباديل_ريبلتشارس": "spylls.hunspell.algo.permutations.replchars",
    "سبيلس_هونسبيل_الجو_تباديل_سوابتشار": "spylls.hunspell.algo.permutations.swapchar",
    "سبيلس_هونسبيل_الجو_تباديل_فورجوتشار": "spylls.hunspell.algo.permutations.forgotchar",
    "سبيلس_هونسبيل_الجو_تباديل_لونجسوابتشار": "spylls.hunspell.algo.permutations.longswapchar",
    "سبيلس_هونسبيل_الجو_تباديل_مابتشارس": "spylls.hunspell.algo.permutations.mapchars",
    "سبيلس_هونسبيل_الجو_تباديل_موفيتشار": "spylls.hunspell.algo.permutations.movechar",
    "سبيلس_هونسبيل_الجو_تباديل_يكستراتشار": "spylls.hunspell.algo.permutations.extrachar",
    "سبيلس_هونسبيل_الجو_تري_تري": "spylls.hunspell.algo.trie.Trie",
    "سبيلس_هونسبيل_الجو_تري_تري_بوت": "spylls.hunspell.algo.trie.Trie.put",
    "سبيلس_هونسبيل_الجو_تري_تري_ترافيرس": "spylls.hunspell.algo.trie.Trie.traverse",
    "سبيلس_هونسبيل_الجو_تري_تري_ضبط": "spylls.hunspell.algo.trie.Trie.set",
    "سبيلس_هونسبيل_الجو_تري_تري_لوكوب": "spylls.hunspell.algo.trie.Trie.lookup",
    "سبيلس_هونسبيل_الجو_تري_ليف": "spylls.hunspell.algo.trie.Leaf",
    "سبيلس_هونسبيل_الجو_سوجيست_سوجيست": "spylls.hunspell.algo.suggest.Suggest",
    "سبيلس_هونسبيل_الجو_سوجيست_سوجيست_سوجيستيونس": "spylls.hunspell.algo.suggest.Suggest.suggestions",
    "سبيلس_هونسبيل_الجو_سوجيست_سوجيست_فونيت_سوجيستيونس": "spylls.hunspell.algo.suggest.Suggest.phonet_suggestions",
    "سبيلس_هونسبيل_الجو_سوجيست_سوجيست_نجرام_سوجيستيونس": "spylls.hunspell.algo.suggest.Suggest.ngram_suggestions",
    "سبيلس_هونسبيل_الجو_سوجيست_سوجيست_وس_داش": "spylls.hunspell.algo.suggest.Suggest.use_dash",
    "سبيلس_هونسبيل_الجو_سوجيست_سوجيست_يديت_سوجيستيونس": "spylls.hunspell.algo.suggest.Suggest.edit_suggestions",
    "سبيلس_هونسبيل_الجو_سوجيست_سوجيست_يديتس": "spylls.hunspell.algo.suggest.Suggest.edits",
    "سبيلس_هونسبيل_الجو_سوجيست_سوجيستيون": "spylls.hunspell.algo.suggest.Suggestion",
    "سبيلس_هونسبيل_الجو_سوجيست_سوجيستيون_ريبلاك": "spylls.hunspell.algo.suggest.Suggestion.replace",
    "سبيلس_هونسبيل_الجو_سوجيست_مولتي_كلمة_سوجيستيون": "spylls.hunspell.algo.suggest.MultiWordSuggestion",
    "سبيلس_هونسبيل_الجو_سوجيست_مولتي_كلمة_سوجيستيون_سترينجيفي": "spylls.hunspell.algo.suggest.MultiWordSuggestion.stringify",
    "سبيلس_هونسبيل_الجو_فونيت_سوجيست_فونيت_سوجيست": "spylls.hunspell.algo.phonet_suggest.phonet_suggest",
    "سبيلس_هونسبيل_الجو_فونيت_سوجيست_فينال_سكور": "spylls.hunspell.algo.phonet_suggest.final_score",
    "سبيلس_هونسبيل_الجو_فونيت_سوجيست_ميتافون": "spylls.hunspell.algo.phonet_suggest.metaphone",
    "سبيلس_هونسبيل_الجو_كابيتاليزاتيون_توركيك_كاسينج": "spylls.hunspell.algo.capitalization.TurkicCasing",
    "سبيلس_هونسبيل_الجو_كابيتاليزاتيون_توركيك_كاسينج_لوير": "spylls.hunspell.algo.capitalization.TurkicCasing.lower",
    "سبيلس_هونسبيل_الجو_كابيتاليزاتيون_توركيك_كاسينج_وبير": "spylls.hunspell.algo.capitalization.TurkicCasing.upper",
    "سبيلس_هونسبيل_الجو_كابيتاليزاتيون_جيرمان_كاسينج": "spylls.hunspell.algo.capitalization.GermanCasing",
    "سبيلس_هونسبيل_الجو_كابيتاليزاتيون_جيرمان_كاسينج_جويس": "spylls.hunspell.algo.capitalization.GermanCasing.guess",
    "سبيلس_هونسبيل_الجو_كابيتاليزاتيون_جيرمان_كاسينج_لوير": "spylls.hunspell.algo.capitalization.GermanCasing.lower",
    "سبيلس_هونسبيل_الجو_كابيتاليزاتيون_كاسينج": "spylls.hunspell.algo.capitalization.Casing",
    "سبيلس_هونسبيل_الجو_كابيتاليزاتيون_كاسينج_جويس": "spylls.hunspell.algo.capitalization.Casing.guess",
    "سبيلس_هونسبيل_الجو_كابيتاليزاتيون_كاسينج_فاريانتس": "spylls.hunspell.algo.capitalization.Casing.variants",
    "سبيلس_هونسبيل_الجو_كابيتاليزاتيون_كاسينج_كابيتاليز": "spylls.hunspell.algo.capitalization.Casing.capitalize",
    "سبيلس_هونسبيل_الجو_كابيتاليزاتيون_كاسينج_كوريكتيونس": "spylls.hunspell.algo.capitalization.Casing.corrections",
    "سبيلس_هونسبيل_الجو_كابيتاليزاتيون_كاسينج_كويرك": "spylls.hunspell.algo.capitalization.Casing.coerce",
    "سبيلس_هونسبيل_الجو_كابيتاليزاتيون_كاسينج_لوير": "spylls.hunspell.algo.capitalization.Casing.lower",
    "سبيلس_هونسبيل_الجو_كابيتاليزاتيون_كاسينج_لويرفيرست": "spylls.hunspell.algo.capitalization.Casing.lowerfirst",
    "سبيلس_هونسبيل_الجو_كابيتاليزاتيون_كاسينج_وبير": "spylls.hunspell.algo.capitalization.Casing.upper",
    "سبيلس_هونسبيل_الجو_كابيتاليزاتيون_نوع": "spylls.hunspell.algo.capitalization.Type",
    "سبيلس_هونسبيل_الجو_لوكوب_افيكس_فورم": "spylls.hunspell.algo.lookup.AffixForm",
    "سبيلس_هونسبيل_الجو_لوكوب_افيكس_فورم_أعلام": "spylls.hunspell.algo.lookup.AffixForm.flags",
    "سبيلس_هونسبيل_الجو_لوكوب_افيكس_فورم_ريبلاك": "spylls.hunspell.algo.lookup.AffixForm.replace",
    "سبيلس_هونسبيل_الجو_لوكوب_افيكس_فورم_كل_افيكسيس": "spylls.hunspell.algo.lookup.AffixForm.all_affixes",
    "سبيلس_هونسبيل_الجو_لوكوب_افيكس_فورم_هل_أساس": "spylls.hunspell.algo.lookup.AffixForm.is_base",
    "سبيلس_هونسبيل_الجو_لوكوب_افيكس_فورم_يملك_افيكسيس": "spylls.hunspell.algo.lookup.AffixForm.has_affixes",
    "سبيلس_هونسبيل_الجو_لوكوب_كومباوند_بوس": "spylls.hunspell.algo.lookup.CompoundPos",
    "سبيلس_هونسبيل_الجو_لوكوب_كومباوند_فورم": "spylls.hunspell.algo.lookup.CompoundForm",
    "سبيلس_هونسبيل_الجو_لوكوب_لوكوب": "spylls.hunspell.algo.lookup.Lookup",
    "سبيلس_هونسبيل_الجو_لوكوب_لوكوب_افيكس_فورمس": "spylls.hunspell.algo.lookup.Lookup.affix_forms",
    "سبيلس_هونسبيل_الجو_لوكوب_لوكوب_برودوك_افيكس_فورمس": "spylls.hunspell.algo.lookup.Lookup.produce_affix_forms",
    "سبيلس_هونسبيل_الجو_لوكوب_لوكوب_بريك_كلمة": "spylls.hunspell.algo.lookup.Lookup.break_word",
    "سبيلس_هونسبيل_الجو_لوكوب_لوكوب_جود_فورمس": "spylls.hunspell.algo.lookup.Lookup.good_forms",
    "سبيلس_هونسبيل_الجو_لوكوب_لوكوب_ديبريفيكس": "spylls.hunspell.algo.lookup.Lookup.deprefix",
    "سبيلس_هونسبيل_الجو_لوكوب_لوكوب_ديسوفيكس": "spylls.hunspell.algo.lookup.Lookup.desuffix",
    "سبيلس_هونسبيل_الجو_لوكوب_لوكوب_كومباوند_فورمس": "spylls.hunspell.algo.lookup.Lookup.compound_forms",
    "سبيلس_هونسبيل_الجو_لوكوب_لوكوب_كومباوندس_حسب_أعلام": "spylls.hunspell.algo.lookup.Lookup.compounds_by_flags",
    "سبيلس_هونسبيل_الجو_لوكوب_لوكوب_كومباوندس_حسب_روليس": "spylls.hunspell.algo.lookup.Lookup.compounds_by_rules",
    "سبيلس_هونسبيل_الجو_لوكوب_لوكوب_هل_باد_كومباوند": "spylls.hunspell.algo.lookup.Lookup.is_bad_compound",
    "سبيلس_هونسبيل_الجو_لوكوب_لوكوب_هل_جود_فورم": "spylls.hunspell.algo.lookup.Lookup.is_good_form",
    "سبيلس_هونسبيل_الجو_نجرام_سوجيست_بريسيس_افيكس_سكور": "spylls.hunspell.algo.ngram_suggest.precise_affix_score",
    "سبيلس_هونسبيل_الجو_نجرام_سوجيست_ديتيكت_ثريشولد": "spylls.hunspell.algo.ngram_suggest.detect_threshold",
    "سبيلس_هونسبيل_الجو_نجرام_سوجيست_راوغ_افيكس_سكور": "spylls.hunspell.algo.ngram_suggest.rough_affix_score",
    "سبيلس_هونسبيل_الجو_نجرام_سوجيست_روت_سكور": "spylls.hunspell.algo.ngram_suggest.root_score",
    "سبيلس_هونسبيل_الجو_نجرام_سوجيست_صفّي_جويسيس": "spylls.hunspell.algo.ngram_suggest.filter_guesses",
    "سبيلس_هونسبيل_الجو_نجرام_سوجيست_فورمس_فور": "spylls.hunspell.algo.ngram_suggest.forms_for",
    "سبيلس_هونسبيل_الجو_نجرام_سوجيست_نجرام_سوجيست": "spylls.hunspell.algo.ngram_suggest.ngram_suggest",
    "سبيلس_هونسبيل_الجو_نص_ميتريكس_كومونتشاراكتيرس": "spylls.hunspell.algo.string_metrics.commoncharacters",
    "سبيلس_هونسبيل_الجو_نص_ميتريكس_لكسلين": "spylls.hunspell.algo.string_metrics.lcslen",
    "سبيلس_هونسبيل_الجو_نص_ميتريكس_ليفتكومونسوبسترينج": "spylls.hunspell.algo.string_metrics.leftcommonsubstring",
    "سبيلس_هونسبيل_الجو_نص_ميتريكس_نجرام": "spylls.hunspell.algo.string_metrics.ngram",
    "سبيلس_هونسبيل_بيانات_اف_اف": "spylls.hunspell.data.aff.Aff",
    "سبيلس_هونسبيل_بيانات_اف_افيكس": "spylls.hunspell.data.aff.Affix",
    "سبيلس_هونسبيل_بيانات_اف_بريفيكس": "spylls.hunspell.data.aff.Prefix",
    "سبيلس_هونسبيل_بيانات_اف_بريك_باتيرن": "spylls.hunspell.data.aff.BreakPattern",
    "سبيلس_هونسبيل_بيانات_اف_ريب_باتيرن": "spylls.hunspell.data.aff.RepPattern",
    "سبيلس_هونسبيل_بيانات_اف_سوفيكس": "spylls.hunspell.data.aff.Suffix",
    "سبيلس_هونسبيل_بيانات_اف_فونيت_تابل": "spylls.hunspell.data.aff.PhonetTable",
    "سبيلس_هونسبيل_بيانات_اف_فونيت_تابل_بارس_رول": "spylls.hunspell.data.aff.PhonetTable.parse_rule",
    "سبيلس_هونسبيل_بيانات_اف_كومباوند_باتيرن": "spylls.hunspell.data.aff.CompoundPattern",
    "سبيلس_هونسبيل_بيانات_اف_كومباوند_باتيرن_طابق": "spylls.hunspell.data.aff.CompoundPattern.match",
    "سبيلس_هونسبيل_بيانات_اف_كومباوند_رول": "spylls.hunspell.data.aff.CompoundRule",
    "سبيلس_هونسبيل_بيانات_اف_كومباوند_رول_بارتيال_طابق": "spylls.hunspell.data.aff.CompoundRule.partial_match",
    "سبيلس_هونسبيل_بيانات_اف_كومباوند_رول_فولماتش": "spylls.hunspell.data.aff.CompoundRule.fullmatch",
    "سبيلس_هونسبيل_بيانات_اف_كونف_تابل": "spylls.hunspell.data.aff.ConvTable",
    "سبيلس_هونسبيل_بيانات_اف_يجنور": "spylls.hunspell.data.aff.Ignore",
    "سبيلس_هونسبيل_بيانات_ديك_ديك": "spylls.hunspell.data.dic.Dic",
    "سبيلس_هونسبيل_بيانات_ديك_ديك_ألحق": "spylls.hunspell.data.dic.Dic.append",
    "سبيلس_هونسبيل_بيانات_ديك_ديك_هومونيمس": "spylls.hunspell.data.dic.Dic.homonyms",
    "سبيلس_هونسبيل_بيانات_ديك_ديك_يملك_علم": "spylls.hunspell.data.dic.Dic.has_flag",
    "سبيلس_هونسبيل_بيانات_ديك_كلمة": "spylls.hunspell.data.dic.Word",
    "سبيلس_هونسبيل_ديكتيوناري_ديكتيوناري": "spylls.hunspell.dictionary.Dictionary",
    "سبيلس_هونسبيل_ديكتيوناري_ديكتيوناري_سوجيست": "spylls.hunspell.dictionary.Dictionary.suggest",
    "سبيلس_هونسبيل_ديكتيوناري_ديكتيوناري_فروم_اضمم": "spylls.hunspell.dictionary.Dictionary.from_zip",
    "سبيلس_هونسبيل_ديكتيوناري_ديكتيوناري_فروم_سيستيم": "spylls.hunspell.dictionary.Dictionary.from_system",
    "سبيلس_هونسبيل_ديكتيوناري_ديكتيوناري_فروم_فيليس": "spylls.hunspell.dictionary.Dictionary.from_files",
    "سبيلس_هونسبيل_ديكتيوناري_ديكتيوناري_لوكوب": "spylls.hunspell.dictionary.Dictionary.lookup",
    "سبيلس_هونسبيل_ريديرس_اف_اقرأ_اف": "spylls.hunspell.readers.aff.read_aff",
    "سبيلس_هونسبيل_ريديرس_اف_اقرأ_ديريكتيف": "spylls.hunspell.readers.aff.read_directive",
    "سبيلس_هونسبيل_ريديرس_اف_اقرأ_قيمة": "spylls.hunspell.readers.aff.read_value",
    "سبيلس_هونسبيل_ريديرس_اف_كونتيكست": "spylls.hunspell.readers.aff.Context",
    "سبيلس_هونسبيل_ريديرس_اف_كونتيكست_بارس_أعلام": "spylls.hunspell.readers.aff.Context.parse_flags",
    "سبيلس_هونسبيل_ريديرس_اف_كونتيكست_بارس_علم": "spylls.hunspell.readers.aff.Context.parse_flag",
    "سبيلس_هونسبيل_ريديرس_اف_ماك_افيكس": "spylls.hunspell.readers.aff.make_affix",
    "سبيلس_هونسبيل_ريديرس_ديك_اقرأ_ديك": "spylls.hunspell.readers.dic.read_dic",
    "سبيلس_هونسبيل_ريديرس_ديك_بارس_بيانات": "spylls.hunspell.readers.dic.parse_data",
    "سبيلس_هونسبيل_ريديرس_ملف_ريدير_أساس_ريدير": "spylls.hunspell.readers.file_reader.BaseReader",
    "سبيلس_هونسبيل_ريديرس_ملف_ريدير_أساس_ريدير_ريدلينيس": "spylls.hunspell.readers.file_reader.BaseReader.readlines",
    "سبيلس_هونسبيل_ريديرس_ملف_ريدير_أساس_ريدير_ريسيت_ينكودينج": "spylls.hunspell.readers.file_reader.BaseReader.reset_encoding",
    "سبيلس_هونسبيل_ريديرس_ملف_ريدير_أساس_ريدير_ريسيت_يو": "spylls.hunspell.readers.file_reader.BaseReader.reset_io",
    "سبيلس_هونسبيل_ريديرس_ملف_ريدير_اضمم_ريدير": "spylls.hunspell.readers.file_reader.ZipReader",
    "سبيلس_هونسبيل_ريديرس_ملف_ريدير_اضمم_ريدير_ريسيت_ينكودينج": "spylls.hunspell.readers.file_reader.ZipReader.reset_encoding",
    "سبيلس_هونسبيل_ريديرس_ملف_ريدير_ملف_ريدير": "spylls.hunspell.readers.file_reader.FileReader",
    "سبيلس_هونسبيل_ريديرس_ملف_ريدير_ملف_ريدير_ريسيت_ينكودينج": "spylls.hunspell.readers.file_reader.FileReader.reset_encoding",
}

SPYLLS_CONSTS = {
    "سبيلس_هونسبيل_الجو_تباديل_MAX_CHAR_ديستانك": "spylls.hunspell.algo.permutations.MAX_CHAR_DISTANCE",
    "سبيلس_هونسبيل_الجو_سوجيست_ماكسفونسوجس": "spylls.hunspell.algo.suggest.MAXPHONSUGS",
    "سبيلس_هونسبيل_الجو_سوجيست_ماكسوجيستيونس": "spylls.hunspell.algo.suggest.MAXSUGGESTIONS",
    "سبيلس_هونسبيل_الجو_فونيت_سوجيست_MAX_ROOTS": "spylls.hunspell.algo.phonet_suggest.MAX_ROOTS",
    "سبيلس_هونسبيل_الجو_نجرام_سوجيست_MAX_ROOTS": "spylls.hunspell.algo.ngram_suggest.MAX_ROOTS",
    "سبيلس_هونسبيل_الجو_نجرام_سوجيست_MAX_جويسيس": "spylls.hunspell.algo.ngram_suggest.MAX_GUESSES",
    "سبيلس_هونسبيل_بيانات_اف_اف_FLAG": "spylls.hunspell.data.aff.Aff.FLAG",
    "سبيلس_هونسبيل_بيانات_اف_اف_KEY": "spylls.hunspell.data.aff.Aff.KEY",
    "سبيلس_هونسبيل_بيانات_اف_اف_SET": "spylls.hunspell.data.aff.Aff.SET",
    "سبيلس_هونسبيل_بيانات_اف_اف_TRY": "spylls.hunspell.data.aff.Aff.TRY",
    "سبيلس_هونسبيل_بيانات_اف_اف_تشيكشاربس": "spylls.hunspell.data.aff.Aff.CHECKSHARPS",
    "سبيلس_هونسبيل_بيانات_اف_اف_تشيكومباوندتريبل": "spylls.hunspell.data.aff.Aff.CHECKCOMPOUNDTRIPLE",
    "سبيلس_هونسبيل_بيانات_اف_اف_تشيكومباوندريب": "spylls.hunspell.data.aff.Aff.CHECKCOMPOUNDREP",
    "سبيلس_هونسبيل_بيانات_اف_اف_تشيكومباوندكاس": "spylls.hunspell.data.aff.Aff.CHECKCOMPOUNDCASE",
    "سبيلس_هونسبيل_بيانات_اف_اف_تشيكومباوندوب": "spylls.hunspell.data.aff.Aff.CHECKCOMPOUNDDUP",
    "سبيلس_هونسبيل_بيانات_اف_اف_سيمبليفيدتريبل": "spylls.hunspell.data.aff.Aff.SIMPLIFIEDTRIPLE",
    "سبيلس_هونسبيل_بيانات_اف_اف_فوربيدوارن": "spylls.hunspell.data.aff.Aff.FORBIDWARN",
    "سبيلس_هونسبيل_بيانات_اف_اف_فولستريب": "spylls.hunspell.data.aff.Aff.FULLSTRIP",
    "سبيلس_هونسبيل_بيانات_اف_اف_كومباوندموريسوفيكسيس": "spylls.hunspell.data.aff.Aff.COMPOUNDMORESUFFIXES",
    "سبيلس_هونسبيل_بيانات_اف_اف_كومباوندمين": "spylls.hunspell.data.aff.Aff.COMPOUNDMIN",
    "سبيلس_هونسبيل_بيانات_اف_اف_كومبليكسبريفيكسيس": "spylls.hunspell.data.aff.Aff.COMPLEXPREFIXES",
    "سبيلس_هونسبيل_بيانات_اف_اف_ماكسديف": "spylls.hunspell.data.aff.Aff.MAXDIFF",
    "سبيلس_هونسبيل_بيانات_اف_اف_ماكسكبدسوجس": "spylls.hunspell.data.aff.Aff.MAXCPDSUGS",
    "سبيلس_هونسبيل_بيانات_اف_اف_ماكسنجرامسوجس": "spylls.hunspell.data.aff.Aff.MAXNGRAMSUGS",
    "سبيلس_هونسبيل_بيانات_اف_اف_نوسبليتسوجس": "spylls.hunspell.data.aff.Aff.NOSPLITSUGS",
    "سبيلس_هونسبيل_بيانات_اف_اف_ونليماكسديف": "spylls.hunspell.data.aff.Aff.ONLYMAXDIFF",
}

IMPORT_MODULES = ['spylls', 'spylls.hunspell.algo.capitalization', 'spylls.hunspell.algo.lookup', 'spylls.hunspell.algo.ngram_suggest', 'spylls.hunspell.algo.permutations', 'spylls.hunspell.algo.phonet_suggest', 'spylls.hunspell.algo.string_metrics', 'spylls.hunspell.algo.suggest', 'spylls.hunspell.algo.trie', 'spylls.hunspell.data.aff', 'spylls.hunspell.data.dic', 'spylls.hunspell.dictionary', 'spylls.hunspell.readers.aff', 'spylls.hunspell.readers.dic', 'spylls.hunspell.readers.file_reader']
IMPORT_CHECK = r"(?<![\w.])(?:spylls)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SPYLLS_HELP = [
    "# spylls - مكتبة spylls للغة APL",
]

_SPYLLS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _spylls_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SPYLLS_CONSTS:
        return SPYLLS_CONSTS[word]
    if word in SPYLLS_FUNCS:
        return SPYLLS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SPYLLS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SPYLLS_TOKEN.sub(_spylls_replace, text)
