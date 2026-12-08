# مكتبة ai_shorthand_tool للغة APL

مكتبة ai_shorthand للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `ai_shorthand`.

## التثبيت

```
عمار مكتبة تحميل ai_shorthand_tool
```

أو من داخل مشروعك:

```apl
استورد ai_shorthand
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `ai_shorthand`، فلازم تكون متسطبة:

```
pip install ai-shorthand-tool
```

## الكلمات اللي بتضيفها

**80 عنصراً عربياً** (الدوال: 80، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ي_شورثاند_است_بارسير_AST_بارسير` | `ai_shorthand.ast_parser.ASTParser` | دالة |
| `ي_شورثاند_است_بارسير_AST_بارسير_بارس_ملف` | `ai_shorthand.ast_parser.ASTParser.parse_file` | دالة |
| `ي_شورثاند_است_بارسير_AST_بارسير_جلب_سوماري` | `ai_shorthand.ast_parser.ASTParser.get_summary` | دالة |
| `ي_شورثاند_است_بارسير_AST_بارسير_جلب_كل_سيجناتوريس` | `ai_shorthand.ast_parser.ASTParser.get_all_signatures` | دالة |
| `ي_شورثاند_است_بارسير_فونكتيون_سيجناتور` | `ai_shorthand.ast_parser.FunctionSignature` | دالة |
| `ي_شورثاند_است_بارسير_فونكتيون_سيجناتور_إلى_قاموس` | `ai_shorthand.ast_parser.FunctionSignature.to_dict` | دالة |
| `ي_شورثاند_است_بارسير_كلاس_سيجناتور` | `ai_shorthand.ast_parser.ClassSignature` | دالة |
| `ي_شورثاند_است_بارسير_كلاس_سيجناتور_إلى_قاموس` | `ai_shorthand.ast_parser.ClassSignature.to_dict` | دالة |
| `ي_شورثاند_باتيرن_سكانير_باتيرن` | `ai_shorthand.pattern_scanner.Pattern` | دالة |
| `ي_شورثاند_باتيرن_سكانير_باتيرن_إلى_قاموس` | `ai_shorthand.pattern_scanner.Pattern.to_dict` | دالة |
| `ي_شورثاند_باتيرن_سكانير_باتيرن_سكانير` | `ai_shorthand.pattern_scanner.PatternScanner` | دالة |
| `ي_شورثاند_باتيرن_سكانير_باتيرن_سكانير_جد_باتيرنس` | `ai_shorthand.pattern_scanner.PatternScanner.find_patterns` | دالة |
| `ي_شورثاند_باتيرن_سكانير_باتيرن_سكانير_جلب_باتيرن_انوتاتيونس` | `ai_shorthand.pattern_scanner.PatternScanner.get_pattern_annotations` | دالة |
| `ي_شورثاند_باتيرن_سكانير_باتيرن_سكانير_جلب_باتيرنس_حسب_ملف` | `ai_shorthand.pattern_scanner.PatternScanner.get_patterns_by_file` | دالة |
| `ي_شورثاند_باتيرن_سكانير_باتيرن_سكانير_جلب_توب_باتيرنس` | `ai_shorthand.pattern_scanner.PatternScanner.get_top_patterns` | دالة |
| `ي_شورثاند_باتيرن_سكانير_باتيرن_سكانير_جلب_سوماري` | `ai_shorthand.pattern_scanner.PatternScanner.get_summary` | دالة |
| `ي_شورثاند_باتيرن_سكانير_باتيرن_سكانير_فهرس_سيجناتوريس` | `ai_shorthand.pattern_scanner.PatternScanner.index_signatures` | دالة |
| `ي_شورثاند_باتيرن_سكانير_باتيرن_كلوستير` | `ai_shorthand.pattern_scanner.PatternCluster` | دالة |
| `ي_شورثاند_باراليل_ينديكسير_باراليل_ينديكسير` | `ai_shorthand.parallel_indexer.ParallelIndexer` | دالة |
| `ي_شورثاند_باراليل_ينديكسير_باراليل_ينديكسير_امسح_ذاكرة_مؤقتة` | `ai_shorthand.parallel_indexer.ParallelIndexer.clear_cache` | دالة |
| `ي_شورثاند_باراليل_ينديكسير_باراليل_ينديكسير_جلب_فهرس_إحصاءات` | `ai_shorthand.parallel_indexer.ParallelIndexer.get_index_stats` | دالة |
| `ي_شورثاند_باراليل_ينديكسير_باراليل_ينديكسير_حمّل_فهرس` | `ai_shorthand.parallel_indexer.ParallelIndexer.load_index` | دالة |
| `ي_شورثاند_باراليل_ينديكسير_باراليل_ينديكسير_فهرس_كوديباس` | `ai_shorthand.parallel_indexer.ParallelIndexer.index_codebase` | دالة |
| `ي_شورثاند_باراليل_ينديكسير_باراليل_ينديكسير_فهرس_ماسيف_كوديباس` | `ai_shorthand.parallel_indexer.ParallelIndexer.index_massive_codebase` | دالة |
| `ي_شورثاند_باراليل_ينديكسير_باراليل_ينديكسير_ميرج_ينديكسيس` | `ai_shorthand.parallel_indexer.ParallelIndexer.merge_indexes` | دالة |
| `ي_شورثاند_باراليل_ينديكسير_فهرس_إعداد` | `ai_shorthand.parallel_indexer.IndexConfig` | دالة |
| `ي_شورثاند_باراليل_ينديكسير_كوديباس_فهرس` | `ai_shorthand.parallel_indexer.CodebaseIndex` | دالة |
| `ي_شورثاند_باراليل_ينديكسير_كوديباس_فهرس_إلى_قاموس` | `ai_shorthand.parallel_indexer.CodebaseIndex.to_dict` | دالة |
| `ي_شورثاند_دوبليكاتيون_ديتيكتور_دوبليكات_جمّع` | `ai_shorthand.duplication_detector.DuplicateGroup` | دالة |
| `ي_شورثاند_دوبليكاتيون_ديتيكتور_دوبليكاتيون_ديتيكتور` | `ai_shorthand.duplication_detector.DuplicationDetector` | دالة |
| `ي_شورثاند_دوبليكاتيون_ديتيكتور_دوبليكاتيون_ديتيكتور_اناليز_باتيرنس` | `ai_shorthand.duplication_detector.DuplicationDetector.analyze_patterns` | دالة |
| `ي_شورثاند_دوبليكاتيون_ديتيكتور_دوبليكاتيون_ديتيكتور_جد_سيميلار_فونكتيونس` | `ai_shorthand.duplication_detector.DuplicationDetector.find_similar_functions` | دالة |
| `ي_شورثاند_دوبليكاتيون_ديتيكتور_دوبليكاتيون_ديتيكتور_جلب_دوبليكاتيون_هوتسبوتس` | `ai_shorthand.duplication_detector.DuplicationDetector.get_duplication_hotspots` | دالة |
| `ي_شورثاند_دوبليكاتيون_ديتيكتور_دوبليكاتيون_ديتيكتور_يكسبورت_ريبورت` | `ai_shorthand.duplication_detector.DuplicationDetector.export_report` | دالة |
| `ي_شورثاند_دوبليكاتيون_ديتيكتور_دوبليكاتيون_ريبورت` | `ai_shorthand.duplication_detector.DuplicationReport` | دالة |
| `ي_شورثاند_دوبليكاتيون_ديتيكتور_دوبليكاتيون_ريبورت_إلى_قاموس` | `ai_shorthand.duplication_detector.DuplicationReport.to_dict` | دالة |
| `ي_شورثاند_ديبوج_ينتيليجينك_ديبوج_سيسيون` | `ai_shorthand.debug_intelligence.DebugSession` | دالة |
| `ي_شورثاند_ديبوج_ينتيليجينك_ديبوج_ينتيليجينك` | `ai_shorthand.debug_intelligence.DebugIntelligence` | دالة |
| `ي_شورثاند_ديبوج_ينتيليجينك_ديبوج_ينتيليجينك_اناليز_فور_بوجس` | `ai_shorthand.debug_intelligence.DebugIntelligence.analyze_for_bugs` | دالة |
| `ي_شورثاند_ديبوج_ينتيليجينك_ديبوج_ينتيليجينك_بدء_ديبوج_سيسيون` | `ai_shorthand.debug_intelligence.DebugIntelligence.start_debug_session` | دالة |
| `ي_شورثاند_ديبوج_ينتيليجينك_ديبوج_ينتيليجينك_جلب_سيسيون_سوماري` | `ai_shorthand.debug_intelligence.DebugIntelligence.get_session_summary` | دالة |
| `ي_شورثاند_ديبوج_ينتيليجينك_ديبوج_ينتيليجينك_جينيرات_ريفاكتورينج_بلان` | `ai_shorthand.debug_intelligence.DebugIntelligence.generate_refactoring_plan` | دالة |
| `ي_شورثاند_ديبوج_ينتيليجينك_ديبوج_ينتيليجينك_ديبوج_سيسيون_اسك` | `ai_shorthand.debug_intelligence.DebugIntelligence.debug_session_ask` | دالة |
| `ي_شورثاند_ديبوج_ينتيليجينك_ديبوج_ينتيليجينك_ديتيكت_كود_سميلس` | `ai_shorthand.debug_intelligence.DebugIntelligence.detect_code_smells` | دالة |
| `ي_شورثاند_ديبوج_ينتيليجينك_ديبوج_ينتيليجينك_سوجيست_فيتور_اديتيونس` | `ai_shorthand.debug_intelligence.DebugIntelligence.suggest_feature_additions` | دالة |
| `ي_شورثاند_ديبوج_ينتيليجينك_ديبوج_ينتيليجينك_يكسبورت_ديبوج_ريبورت` | `ai_shorthand.debug_intelligence.DebugIntelligence.export_debug_report` | دالة |
| `ي_شورثاند_ديبوج_ينتيليجينك_كود_سميل` | `ai_shorthand.debug_intelligence.CodeSmell` | دالة |
| `ي_شورثاند_شورثاند_جينيراتور_شورثاند_إعداد` | `ai_shorthand.shorthand_generator.ShorthandConfig` | دالة |
| `ي_شورثاند_شورثاند_جينيراتور_شورثاند_جينيراتور` | `ai_shorthand.shorthand_generator.ShorthandGenerator` | دالة |
| `ي_شورثاند_شورثاند_جينيراتور_شورثاند_جينيراتور_جلب_باتيرن_سوماري` | `ai_shorthand.shorthand_generator.ShorthandGenerator.get_pattern_summary` | دالة |
| `ي_شورثاند_شورثاند_جينيراتور_شورثاند_جينيراتور_جينيرات_باتش` | `ai_shorthand.shorthand_generator.ShorthandGenerator.generate_batch` | دالة |
| `ي_شورثاند_شورثاند_جينيراتور_شورثاند_جينيراتور_جينيرات_ملف` | `ai_shorthand.shorthand_generator.ShorthandGenerator.generate_file` | دالة |
| `ي_شورثاند_شورثاند_جينيراتور_شورثاند_جينيراتور_فيناليز_باتيرنس` | `ai_shorthand.shorthand_generator.ShorthandGenerator.finalize_patterns` | دالة |
| `ي_شورثاند_كلي_كلي_مين` | `ai_shorthand.cli.cli_main` | دالة |
| `ي_شورثاند_كود_ينتيليجينك_AI_إعداد` | `ai_shorthand.code_intelligence.AIConfig` | دالة |
| `ي_شورثاند_كود_ينتيليجينك_سيمانتيك_سوماري` | `ai_shorthand.code_intelligence.SemanticSummary` | دالة |
| `ي_شورثاند_كود_ينتيليجينك_كود_ينتيليجينك` | `ai_shorthand.code_intelligence.CodeIntelligence` | دالة |
| `ي_شورثاند_كود_ينتيليجينك_كود_ينتيليجينك_اناليز_باتش_باراليل` | `ai_shorthand.code_intelligence.CodeIntelligence.analyze_batch_parallel` | دالة |
| `ي_شورثاند_كود_ينتيليجينك_كود_ينتيليجينك_بريديكت_بوجس` | `ai_shorthand.code_intelligence.CodeIntelligence.predict_bugs` | دالة |
| `ي_شورثاند_كود_ينتيليجينك_كود_ينتيليجينك_جلب_ينتيليجينك_ريبورت` | `ai_shorthand.code_intelligence.CodeIntelligence.get_intelligence_report` | دالة |
| `ي_شورثاند_كود_ينتيليجينك_كود_ينتيليجينك_جينيرات_سيمانتيك_سوماري` | `ai_shorthand.code_intelligence.CodeIntelligence.generate_semantic_summary` | دالة |
| `ي_شورثاند_كود_ينتيليجينك_كود_ينتيليجينك_سوجيست_فيتوريس` | `ai_shorthand.code_intelligence.CodeIntelligence.suggest_features` | دالة |
| `ي_شورثاند_كود_ينتيليجينك_كود_ينتيليجينك_يكسبلين_كود` | `ai_shorthand.code_intelligence.CodeIntelligence.explain_code` | دالة |
| `ي_شورثاند_كود_ينتيليجينك_كود_ينسيغت` | `ai_shorthand.code_intelligence.CodeInsight` | دالة |
| `ي_شورثاند_كود_ينتيليجينك_كود_ينسيغت_إلى_قاموس` | `ai_shorthand.code_intelligence.CodeInsight.to_dict` | دالة |
| `ي_شورثاند_ليريد_اوتبوت_لير_إعداد` | `ai_shorthand.layered_output.LayerConfig` | دالة |
| `ي_شورثاند_ليريد_اوتبوت_ليريد_اوتبوت` | `ai_shorthand.layered_output.LayeredOutput` | دالة |
| `ي_شورثاند_ليريد_اوتبوت_ليريد_اوتبوت_جلب_توكين_يستيمات` | `ai_shorthand.layered_output.LayeredOutput.get_token_estimate` | دالة |
| `ي_شورثاند_ليريد_اوتبوت_ليريد_اوتبوت_جينيرات_ارتشيتيكتور_طبّق` | `ai_shorthand.layered_output.LayeredOutput.generate_architecture_map` | دالة |
| `ي_شورثاند_ليريد_اوتبوت_ليريد_اوتبوت_جينيرات_باتيرن_ريبورت` | `ai_shorthand.layered_output.LayeredOutput.generate_pattern_report` | دالة |
| `ي_شورثاند_ليريد_اوتبوت_ليريد_اوتبوت_جينيرات_كل` | `ai_shorthand.layered_output.LayeredOutput.generate_all` | دالة |
| `ي_شورثاند_ليريد_اوتبوت_ليريد_اوتبوت_جينيرات_مودول_سوماريس` | `ai_shorthand.layered_output.LayeredOutput.generate_module_summaries` | دالة |
| `ي_شورثاند_ليريد_اوتبوت_ليريد_اوتبوت_جينيرات_وفيرفيو` | `ai_shorthand.layered_output.LayeredOutput.generate_overview` | دالة |
| `ي_شورثاند_ملف_ديسكوفيري_ملف_ديسكوفيري` | `ai_shorthand.file_discovery.FileDiscovery` | دالة |
| `ي_شورثاند_ملف_ديسكوفيري_ملف_ديسكوفيري_جد_فيليس` | `ai_shorthand.file_discovery.FileDiscovery.find_files` | دالة |
| `ي_شورثاند_ملف_ديسكوفيري_ملف_ديسكوفيري_جلب_سوماري` | `ai_shorthand.file_discovery.FileDiscovery.get_summary` | دالة |
| `ي_شورثاند_ملف_ديسكوفيري_ملف_ديسكوفيري_صفّي_حسب_حجم` | `ai_shorthand.file_discovery.FileDiscovery.filter_by_size` | دالة |
| `ي_شورثاند_ملف_ديسكوفيري_ملف_ديسكوفيري_صفّي_حسب_يكستينسيون` | `ai_shorthand.file_discovery.FileDiscovery.filter_by_extension` | دالة |
| `ي_شورثاند_ملف_ديسكوفيري_ملف_معلومات` | `ai_shorthand.file_discovery.FileInfo` | دالة |
| `ي_شورثاند_ملف_ديسكوفيري_ملف_معلومات_إلى_قاموس` | `ai_shorthand.file_discovery.FileInfo.to_dict` | دالة |
