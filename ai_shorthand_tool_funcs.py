"""مولّد تلقائياً — مكتبة ai_shorthand_tool لـ APL.

مكتبة ai_shorthand للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ai_shorthand، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AI_SHORTHAND_TOOL_FUNCS = {
    "ي_شورثاند_است_بارسير_AST_بارسير": "ai_shorthand.ast_parser.ASTParser",
    "ي_شورثاند_است_بارسير_AST_بارسير_بارس_ملف": "ai_shorthand.ast_parser.ASTParser.parse_file",
    "ي_شورثاند_است_بارسير_AST_بارسير_جلب_سوماري": "ai_shorthand.ast_parser.ASTParser.get_summary",
    "ي_شورثاند_است_بارسير_AST_بارسير_جلب_كل_سيجناتوريس": "ai_shorthand.ast_parser.ASTParser.get_all_signatures",
    "ي_شورثاند_است_بارسير_فونكتيون_سيجناتور": "ai_shorthand.ast_parser.FunctionSignature",
    "ي_شورثاند_است_بارسير_فونكتيون_سيجناتور_إلى_قاموس": "ai_shorthand.ast_parser.FunctionSignature.to_dict",
    "ي_شورثاند_است_بارسير_كلاس_سيجناتور": "ai_shorthand.ast_parser.ClassSignature",
    "ي_شورثاند_است_بارسير_كلاس_سيجناتور_إلى_قاموس": "ai_shorthand.ast_parser.ClassSignature.to_dict",
    "ي_شورثاند_باتيرن_سكانير_باتيرن": "ai_shorthand.pattern_scanner.Pattern",
    "ي_شورثاند_باتيرن_سكانير_باتيرن_إلى_قاموس": "ai_shorthand.pattern_scanner.Pattern.to_dict",
    "ي_شورثاند_باتيرن_سكانير_باتيرن_سكانير": "ai_shorthand.pattern_scanner.PatternScanner",
    "ي_شورثاند_باتيرن_سكانير_باتيرن_سكانير_جد_باتيرنس": "ai_shorthand.pattern_scanner.PatternScanner.find_patterns",
    "ي_شورثاند_باتيرن_سكانير_باتيرن_سكانير_جلب_باتيرن_انوتاتيونس": "ai_shorthand.pattern_scanner.PatternScanner.get_pattern_annotations",
    "ي_شورثاند_باتيرن_سكانير_باتيرن_سكانير_جلب_باتيرنس_حسب_ملف": "ai_shorthand.pattern_scanner.PatternScanner.get_patterns_by_file",
    "ي_شورثاند_باتيرن_سكانير_باتيرن_سكانير_جلب_توب_باتيرنس": "ai_shorthand.pattern_scanner.PatternScanner.get_top_patterns",
    "ي_شورثاند_باتيرن_سكانير_باتيرن_سكانير_جلب_سوماري": "ai_shorthand.pattern_scanner.PatternScanner.get_summary",
    "ي_شورثاند_باتيرن_سكانير_باتيرن_سكانير_فهرس_سيجناتوريس": "ai_shorthand.pattern_scanner.PatternScanner.index_signatures",
    "ي_شورثاند_باتيرن_سكانير_باتيرن_كلوستير": "ai_shorthand.pattern_scanner.PatternCluster",
    "ي_شورثاند_باراليل_ينديكسير_باراليل_ينديكسير": "ai_shorthand.parallel_indexer.ParallelIndexer",
    "ي_شورثاند_باراليل_ينديكسير_باراليل_ينديكسير_امسح_ذاكرة_مؤقتة": "ai_shorthand.parallel_indexer.ParallelIndexer.clear_cache",
    "ي_شورثاند_باراليل_ينديكسير_باراليل_ينديكسير_جلب_فهرس_إحصاءات": "ai_shorthand.parallel_indexer.ParallelIndexer.get_index_stats",
    "ي_شورثاند_باراليل_ينديكسير_باراليل_ينديكسير_حمّل_فهرس": "ai_shorthand.parallel_indexer.ParallelIndexer.load_index",
    "ي_شورثاند_باراليل_ينديكسير_باراليل_ينديكسير_فهرس_كوديباس": "ai_shorthand.parallel_indexer.ParallelIndexer.index_codebase",
    "ي_شورثاند_باراليل_ينديكسير_باراليل_ينديكسير_فهرس_ماسيف_كوديباس": "ai_shorthand.parallel_indexer.ParallelIndexer.index_massive_codebase",
    "ي_شورثاند_باراليل_ينديكسير_باراليل_ينديكسير_ميرج_ينديكسيس": "ai_shorthand.parallel_indexer.ParallelIndexer.merge_indexes",
    "ي_شورثاند_باراليل_ينديكسير_فهرس_إعداد": "ai_shorthand.parallel_indexer.IndexConfig",
    "ي_شورثاند_باراليل_ينديكسير_كوديباس_فهرس": "ai_shorthand.parallel_indexer.CodebaseIndex",
    "ي_شورثاند_باراليل_ينديكسير_كوديباس_فهرس_إلى_قاموس": "ai_shorthand.parallel_indexer.CodebaseIndex.to_dict",
    "ي_شورثاند_دوبليكاتيون_ديتيكتور_دوبليكات_جمّع": "ai_shorthand.duplication_detector.DuplicateGroup",
    "ي_شورثاند_دوبليكاتيون_ديتيكتور_دوبليكاتيون_ديتيكتور": "ai_shorthand.duplication_detector.DuplicationDetector",
    "ي_شورثاند_دوبليكاتيون_ديتيكتور_دوبليكاتيون_ديتيكتور_اناليز_باتيرنس": "ai_shorthand.duplication_detector.DuplicationDetector.analyze_patterns",
    "ي_شورثاند_دوبليكاتيون_ديتيكتور_دوبليكاتيون_ديتيكتور_جد_سيميلار_فونكتيونس": "ai_shorthand.duplication_detector.DuplicationDetector.find_similar_functions",
    "ي_شورثاند_دوبليكاتيون_ديتيكتور_دوبليكاتيون_ديتيكتور_جلب_دوبليكاتيون_هوتسبوتس": "ai_shorthand.duplication_detector.DuplicationDetector.get_duplication_hotspots",
    "ي_شورثاند_دوبليكاتيون_ديتيكتور_دوبليكاتيون_ديتيكتور_يكسبورت_ريبورت": "ai_shorthand.duplication_detector.DuplicationDetector.export_report",
    "ي_شورثاند_دوبليكاتيون_ديتيكتور_دوبليكاتيون_ريبورت": "ai_shorthand.duplication_detector.DuplicationReport",
    "ي_شورثاند_دوبليكاتيون_ديتيكتور_دوبليكاتيون_ريبورت_إلى_قاموس": "ai_shorthand.duplication_detector.DuplicationReport.to_dict",
    "ي_شورثاند_ديبوج_ينتيليجينك_ديبوج_سيسيون": "ai_shorthand.debug_intelligence.DebugSession",
    "ي_شورثاند_ديبوج_ينتيليجينك_ديبوج_ينتيليجينك": "ai_shorthand.debug_intelligence.DebugIntelligence",
    "ي_شورثاند_ديبوج_ينتيليجينك_ديبوج_ينتيليجينك_اناليز_فور_بوجس": "ai_shorthand.debug_intelligence.DebugIntelligence.analyze_for_bugs",
    "ي_شورثاند_ديبوج_ينتيليجينك_ديبوج_ينتيليجينك_بدء_ديبوج_سيسيون": "ai_shorthand.debug_intelligence.DebugIntelligence.start_debug_session",
    "ي_شورثاند_ديبوج_ينتيليجينك_ديبوج_ينتيليجينك_جلب_سيسيون_سوماري": "ai_shorthand.debug_intelligence.DebugIntelligence.get_session_summary",
    "ي_شورثاند_ديبوج_ينتيليجينك_ديبوج_ينتيليجينك_جينيرات_ريفاكتورينج_بلان": "ai_shorthand.debug_intelligence.DebugIntelligence.generate_refactoring_plan",
    "ي_شورثاند_ديبوج_ينتيليجينك_ديبوج_ينتيليجينك_ديبوج_سيسيون_اسك": "ai_shorthand.debug_intelligence.DebugIntelligence.debug_session_ask",
    "ي_شورثاند_ديبوج_ينتيليجينك_ديبوج_ينتيليجينك_ديتيكت_كود_سميلس": "ai_shorthand.debug_intelligence.DebugIntelligence.detect_code_smells",
    "ي_شورثاند_ديبوج_ينتيليجينك_ديبوج_ينتيليجينك_سوجيست_فيتور_اديتيونس": "ai_shorthand.debug_intelligence.DebugIntelligence.suggest_feature_additions",
    "ي_شورثاند_ديبوج_ينتيليجينك_ديبوج_ينتيليجينك_يكسبورت_ديبوج_ريبورت": "ai_shorthand.debug_intelligence.DebugIntelligence.export_debug_report",
    "ي_شورثاند_ديبوج_ينتيليجينك_كود_سميل": "ai_shorthand.debug_intelligence.CodeSmell",
    "ي_شورثاند_شورثاند_جينيراتور_شورثاند_إعداد": "ai_shorthand.shorthand_generator.ShorthandConfig",
    "ي_شورثاند_شورثاند_جينيراتور_شورثاند_جينيراتور": "ai_shorthand.shorthand_generator.ShorthandGenerator",
    "ي_شورثاند_شورثاند_جينيراتور_شورثاند_جينيراتور_جلب_باتيرن_سوماري": "ai_shorthand.shorthand_generator.ShorthandGenerator.get_pattern_summary",
    "ي_شورثاند_شورثاند_جينيراتور_شورثاند_جينيراتور_جينيرات_باتش": "ai_shorthand.shorthand_generator.ShorthandGenerator.generate_batch",
    "ي_شورثاند_شورثاند_جينيراتور_شورثاند_جينيراتور_جينيرات_ملف": "ai_shorthand.shorthand_generator.ShorthandGenerator.generate_file",
    "ي_شورثاند_شورثاند_جينيراتور_شورثاند_جينيراتور_فيناليز_باتيرنس": "ai_shorthand.shorthand_generator.ShorthandGenerator.finalize_patterns",
    "ي_شورثاند_كلي_كلي_مين": "ai_shorthand.cli.cli_main",
    "ي_شورثاند_كود_ينتيليجينك_AI_إعداد": "ai_shorthand.code_intelligence.AIConfig",
    "ي_شورثاند_كود_ينتيليجينك_سيمانتيك_سوماري": "ai_shorthand.code_intelligence.SemanticSummary",
    "ي_شورثاند_كود_ينتيليجينك_كود_ينتيليجينك": "ai_shorthand.code_intelligence.CodeIntelligence",
    "ي_شورثاند_كود_ينتيليجينك_كود_ينتيليجينك_اناليز_باتش_باراليل": "ai_shorthand.code_intelligence.CodeIntelligence.analyze_batch_parallel",
    "ي_شورثاند_كود_ينتيليجينك_كود_ينتيليجينك_بريديكت_بوجس": "ai_shorthand.code_intelligence.CodeIntelligence.predict_bugs",
    "ي_شورثاند_كود_ينتيليجينك_كود_ينتيليجينك_جلب_ينتيليجينك_ريبورت": "ai_shorthand.code_intelligence.CodeIntelligence.get_intelligence_report",
    "ي_شورثاند_كود_ينتيليجينك_كود_ينتيليجينك_جينيرات_سيمانتيك_سوماري": "ai_shorthand.code_intelligence.CodeIntelligence.generate_semantic_summary",
    "ي_شورثاند_كود_ينتيليجينك_كود_ينتيليجينك_سوجيست_فيتوريس": "ai_shorthand.code_intelligence.CodeIntelligence.suggest_features",
    "ي_شورثاند_كود_ينتيليجينك_كود_ينتيليجينك_يكسبلين_كود": "ai_shorthand.code_intelligence.CodeIntelligence.explain_code",
    "ي_شورثاند_كود_ينتيليجينك_كود_ينسيغت": "ai_shorthand.code_intelligence.CodeInsight",
    "ي_شورثاند_كود_ينتيليجينك_كود_ينسيغت_إلى_قاموس": "ai_shorthand.code_intelligence.CodeInsight.to_dict",
    "ي_شورثاند_ليريد_اوتبوت_لير_إعداد": "ai_shorthand.layered_output.LayerConfig",
    "ي_شورثاند_ليريد_اوتبوت_ليريد_اوتبوت": "ai_shorthand.layered_output.LayeredOutput",
    "ي_شورثاند_ليريد_اوتبوت_ليريد_اوتبوت_جلب_توكين_يستيمات": "ai_shorthand.layered_output.LayeredOutput.get_token_estimate",
    "ي_شورثاند_ليريد_اوتبوت_ليريد_اوتبوت_جينيرات_ارتشيتيكتور_طبّق": "ai_shorthand.layered_output.LayeredOutput.generate_architecture_map",
    "ي_شورثاند_ليريد_اوتبوت_ليريد_اوتبوت_جينيرات_باتيرن_ريبورت": "ai_shorthand.layered_output.LayeredOutput.generate_pattern_report",
    "ي_شورثاند_ليريد_اوتبوت_ليريد_اوتبوت_جينيرات_كل": "ai_shorthand.layered_output.LayeredOutput.generate_all",
    "ي_شورثاند_ليريد_اوتبوت_ليريد_اوتبوت_جينيرات_مودول_سوماريس": "ai_shorthand.layered_output.LayeredOutput.generate_module_summaries",
    "ي_شورثاند_ليريد_اوتبوت_ليريد_اوتبوت_جينيرات_وفيرفيو": "ai_shorthand.layered_output.LayeredOutput.generate_overview",
    "ي_شورثاند_ملف_ديسكوفيري_ملف_ديسكوفيري": "ai_shorthand.file_discovery.FileDiscovery",
    "ي_شورثاند_ملف_ديسكوفيري_ملف_ديسكوفيري_جد_فيليس": "ai_shorthand.file_discovery.FileDiscovery.find_files",
    "ي_شورثاند_ملف_ديسكوفيري_ملف_ديسكوفيري_جلب_سوماري": "ai_shorthand.file_discovery.FileDiscovery.get_summary",
    "ي_شورثاند_ملف_ديسكوفيري_ملف_ديسكوفيري_صفّي_حسب_حجم": "ai_shorthand.file_discovery.FileDiscovery.filter_by_size",
    "ي_شورثاند_ملف_ديسكوفيري_ملف_ديسكوفيري_صفّي_حسب_يكستينسيون": "ai_shorthand.file_discovery.FileDiscovery.filter_by_extension",
    "ي_شورثاند_ملف_ديسكوفيري_ملف_معلومات": "ai_shorthand.file_discovery.FileInfo",
    "ي_شورثاند_ملف_ديسكوفيري_ملف_معلومات_إلى_قاموس": "ai_shorthand.file_discovery.FileInfo.to_dict",
}

AI_SHORTHAND_TOOL_CONSTS = {
}

IMPORT_MODULES = ['ai_shorthand', 'ai_shorthand.ast_parser', 'ai_shorthand.cli', 'ai_shorthand.code_intelligence', 'ai_shorthand.debug_intelligence', 'ai_shorthand.duplication_detector', 'ai_shorthand.file_discovery', 'ai_shorthand.layered_output', 'ai_shorthand.parallel_indexer', 'ai_shorthand.pattern_scanner', 'ai_shorthand.reasoning_assistant', 'ai_shorthand.shorthand_generator']
IMPORT_CHECK = r"(?<![\w.])(?:ai_shorthand)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AI_SHORTHAND_TOOL_HELP = [
    "# ai_shorthand_tool - مكتبة ai_shorthand للغة APL",
]

_AI_SHORTHAND_TOOL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ai_shorthand_tool_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AI_SHORTHAND_TOOL_CONSTS:
        return AI_SHORTHAND_TOOL_CONSTS[word]
    if word in AI_SHORTHAND_TOOL_FUNCS:
        return AI_SHORTHAND_TOOL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AI_SHORTHAND_TOOL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AI_SHORTHAND_TOOL_TOKEN.sub(_ai_shorthand_tool_replace, text)
