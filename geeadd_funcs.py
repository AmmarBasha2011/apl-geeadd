"""مولّد تلقائياً — مكتبة geeadd لـ APL.

مكتبة geeadd للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية geeadd، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GEEADD_FUNCS = {
    "جياد_اب_2_سكريبت_إنشاء_سيسيون": "geeadd.app2script.create_session",
    "جياد_اب_2_سكريبت_انسخ_إلى_كليبورد": "geeadd.app2script.copy_to_clipboard",
    "جياد_اب_2_سكريبت_جسيكست": "geeadd.app2script.jsext",
    "جياد_اب_2_سكريبت_سانيتيز_كود": "geeadd.app2script.sanitize_code",
    "جياد_اب_2_سكريبت_فاليدات_ي_ورل": "geeadd.app2script.validate_ee_url",
    "جياد_اب_2_سكريبت_فيتش_جس_كود": "geeadd.app2script.fetch_js_code",
    "جياد_اب_2_سكريبت_يرث_ينجين_JS_يكستراكتور_خطأ": "geeadd.app2script.EarthEngineJSExtractorError",
    "جياد_اكل_تشانجير_اسيت_كوليكتور": "geeadd.acl_changer.AssetCollector",
    "جياد_اكل_تشانجير_اسيت_كوليكتور_امسح": "geeadd.acl_changer.AssetCollector.clear",
    "جياد_اكل_تشانجير_اسيت_كوليكتور_جلب_كل_اسيتس": "geeadd.acl_changer.AssetCollector.get_all_assets",
    "جياد_اكل_تشانجير_اكسيس": "geeadd.acl_changer.access",
    "جياد_اكل_تشانجير_بارس_اسيت_مسار": "geeadd.acl_changer.parse_asset_path",
    "جياد_اكل_تشانجير_تشيك_وسير_بيرميسيون": "geeadd.acl_changer.check_user_permission",
    "جياد_اكل_تشانجير_جلب_اسيت_اكل": "geeadd.acl_changer.get_asset_acl",
    "جياد_اكل_تشانجير_جلب_فولدير_ريكورسيف": "geeadd.acl_changer.get_folder_recursive",
    "جياد_اكل_تشانجير_ضبط_اسيت_بيرميسيونس": "geeadd.acl_changer.set_asset_permissions",
    "جياد_اكل_تشانجير_فورمات_وسير_يدينتيفير": "geeadd.acl_changer.format_user_identifier",
    "جياد_باتش_احذف_احذف": "geeadd.batch_delete.delete",
    "جياد_باتش_احذف_احذف_ويث_إعادة_محاولة": "geeadd.batch_delete.delete_with_retry",
    "جياد_باتش_احذف_جلب_اسيت": "geeadd.batch_delete.get_asset",
    "جياد_باتش_احذف_ريكورسيف_باراليل": "geeadd.batch_delete.recursive_parallel",
    "جياد_باتش_احذف_ساف_فيليد_اسيتس": "geeadd.batch_delete.save_failed_assets",
    "جياد_باتش_احذف_هاندل_ينتيروبت": "geeadd.batch_delete.handle_interrupt",
    "جياد_باتش_انسخ_إعادة_محاولة_عند_ي_خطأ": "geeadd.batch_copy.retry_on_ee_error",
    "جياد_باتش_انسخ_إنشاء_فولدير": "geeadd.batch_copy.create_folder",
    "جياد_باتش_انسخ_انسخ": "geeadd.batch_copy.copy",
    "جياد_باتش_انسخ_انسخ_اسيت": "geeadd.batch_copy.copy_asset",
    "جياد_باتش_انسخ_انسخ_اسيت_غلاف": "geeadd.batch_copy.copy_asset_wrapper",
    "جياد_باتش_انسخ_انسخ_يماج_كوليكتيون": "geeadd.batch_copy.copy_image_collection",
    "جياد_باتش_انسخ_جلب_اسيت_ساف": "geeadd.batch_copy.get_asset_safe",
    "جياد_باتش_انسخ_جلب_فولدير_ستروكتور": "geeadd.batch_copy.get_folder_structure",
    "جياد_باتش_انسخ_كاميل_كاس": "geeadd.batch_copy.camel_case",
    "جياد_باتش_انسخ_هاندل_ينتيروبت": "geeadd.batch_copy.handle_interrupt",
    "جياد_باتش_موفير_إعادة_محاولة_عند_ي_خطأ": "geeadd.batch_mover.retry_on_ee_error",
    "جياد_باتش_موفير_إنشاء_فولدير": "geeadd.batch_mover.create_folder",
    "جياد_باتش_موفير_احذف_اسيت_ساف": "geeadd.batch_mover.delete_asset_safe",
    "جياد_باتش_موفير_جلب_اسيت_ساف": "geeadd.batch_mover.get_asset_safe",
    "جياد_باتش_موفير_جلب_فولدير": "geeadd.batch_mover.get_folder",
    "جياد_باتش_موفير_ريكورسيف": "geeadd.batch_mover.recursive",
    "جياد_باتش_موفير_كاميل_كاس": "geeadd.batch_mover.camel_case",
    "جياد_باتش_موفير_كلينوب_يمبتي_ستروكتور": "geeadd.batch_mover.cleanup_empty_structure",
    "جياد_باتش_موفير_موف_اسيت": "geeadd.batch_mover.move_asset",
    "جياد_باتش_موفير_موف_اسيت_غلاف": "geeadd.batch_mover.move_asset_wrapper",
    "جياد_باتش_موفير_موف_يماج_كوليكتيون": "geeadd.batch_mover.move_image_collection",
    "جياد_باتش_موفير_موفير": "geeadd.batch_mover.mover",
    "جياد_باتش_موفير_هاندل_ينتيروبت": "geeadd.batch_mover.handle_interrupt",
    "جياد_سيرتش_فاست_ينهانسيد_GEE_سيرتش": "geeadd.search_fast.EnhancedGEESearch",
    "جياد_سيرتش_فاست_ينهانسيد_GEE_سيرتش_جلب_داتاسيت_فينجيربرينت": "geeadd.search_fast.EnhancedGEESearch.get_dataset_fingerprint",
    "جياد_سيرتش_فاست_ينهانسيد_GEE_سيرتش_جمّع_ريلاتيد_داتاسيتس": "geeadd.search_fast.EnhancedGEESearch.group_related_datasets",
    "جياد_سيرتش_فاست_ينهانسيد_GEE_سيرتش_حمّل_داتاسيتس": "geeadd.search_fast.EnhancedGEESearch.load_datasets",
    "جياد_سيرتش_فاست_ينهانسيد_GEE_سيرتش_سيرتش": "geeadd.search_fast.EnhancedGEESearch.search",
    "جياد_سيرتش_فاست_ينهانسيد_GEE_سيرتش_فورمات_داتاسيت": "geeadd.search_fast.EnhancedGEESearch.format_dataset",
    "جياد_سيرتش_فاست_ينهانسيد_GEE_سيرتش_فيتش_دوكس_كونتينت": "geeadd.search_fast.EnhancedGEESearch.fetch_docs_content",
    "جياد_سيرتش_فاست_ينهانسيد_GEE_سيرتش_كالكولات_ريليفانك_سكور": "geeadd.search_fast.EnhancedGEESearch.calculate_relevance_score",
    "جياد_سيرتش_فاست_ينهانسيد_GEE_سيرتش_يكستراكت_أساس_تيتل": "geeadd.search_fast.EnhancedGEESearch.extract_base_title",
    "جياد_كولور_بريوير_انسخ_إلى_كليبورد": "geeadd.color_brewer.copy_to_clipboard",
    "جياد_كولور_بريوير_جلب_باليت": "geeadd.color_brewer.get_palette",
    "جياد_كولور_بريوير_جينيرات_باليت": "geeadd.color_brewer.generate_palette",
    "جياد_كولور_بريوير_حمّل_باليتيس": "geeadd.color_brewer.load_palettes",
    "جياد_كولور_بريوير_قائمة_باليتيس": "geeadd.color_brewer.list_palettes",
    "جياد_كولور_بريوير_ينتيربولات_باليت": "geeadd.color_brewer.interpolate_palette",
    "جياد_كولور_بريوير_ينتيربولات_كولور": "geeadd.color_brewer.interpolate_color",
    "جياد_ي_اسيت_معلومات_ديسبلي_اسيت_معلومات": "geeadd.ee_asset_info.display_asset_info",
    "جياد_ي_اسيت_معلومات_فورمات_بايتات": "geeadd.ee_asset_info.format_bytes",
    "جياد_ي_اسيت_معلومات_فورمات_تيميستامب": "geeadd.ee_asset_info.format_timestamp",
    "جياد_ي_بروجيكتس_بروجيكت_بيرميسيونس": "geeadd.ee_projects.project_permissions",
    "جياد_ي_بروجيكتس_تشيك_جكلاود": "geeadd.ee_projects.check_gcloud",
    "جياد_ي_بروجيكتس_جلب_بروجيكتس": "geeadd.ee_projects.get_projects",
    "جياد_ي_بروجيكتس_داش_إنشاء_هتمل_داشبورد": "geeadd.ee_projects_dash.create_html_dashboard",
    "جياد_ي_بروجيكتس_داش_بروجيكت_بيرميسيونس_ويث_ريجيستراتيون": "geeadd.ee_projects_dash.project_permissions_with_registration",
    "جياد_ي_بروجيكتس_داش_تشيك_جكلاود": "geeadd.ee_projects_dash.check_gcloud",
    "جياد_ي_بروجيكتس_داش_جلب_بروجيكتس_ويث_داشبورد": "geeadd.ee_projects_dash.get_projects_with_dashboard",
    "جياد_ي_بروجيكتس_داش_جلب_ريجيستراتيون_ستاتوس": "geeadd.ee_projects_dash.get_registration_status",
    "جياد_ي_بروجيكتس_داش_ديسبلي_بروجيكتس_تابل": "geeadd.ee_projects_dash.display_projects_table",
    "جياد_ي_بروجيكتس_داش_قائمة_ينابليد_سيرفيسيس": "geeadd.ee_projects_dash.list_enabled_services",
    "جياد_ي_بروجيكتس_داش_كولورس": "geeadd.ee_projects_dash.Colors",
    "جياد_ي_بروجيكتس_داش_هل_جكلاود_اوثينتيكاتيد": "geeadd.ee_projects_dash.is_gcloud_authenticated",
    "جياد_ي_بروجيكتس_داش_هل_جكلاود_ينستاليد": "geeadd.ee_projects_dash.is_gcloud_installed",
    "جياد_ي_بروجيكتس_داش_هل_هيدليس": "geeadd.ee_projects_dash.is_headless",
    "جياد_ي_بروجيكتس_ديسبلي_بروجيكتس_تابل": "geeadd.ee_projects.display_projects_table",
    "جياد_ي_بروجيكتس_قائمة_ينابليد_سيرفيسيس": "geeadd.ee_projects.list_enabled_services",
    "جياد_ي_بروجيكتس_كولورس": "geeadd.ee_projects.Colors",
    "جياد_ي_بروجيكتس_هل_جكلاود_اوثينتيكاتيد": "geeadd.ee_projects.is_gcloud_authenticated",
    "جياد_ي_بروجيكتس_هل_جكلاود_ينستاليد": "geeadd.ee_projects.is_gcloud_installed",
    "جياد_ي_ديل_ميتا_بروبيرتي_يكسيستس": "geeadd.ee_del_meta.property_exists",
    "جياد_ي_ديل_ميتا_جلب_اسيت_ساف": "geeadd.ee_del_meta.get_asset_safe",
    "جياد_ي_ديل_ميتا_ديلبروب": "geeadd.ee_del_meta.delprop",
    "جياد_ي_ريبورت_اسيت_معلومات": "geeadd.ee_report.AssetInfo",
    "جياد_ي_ريبورت_اكتب_جسون": "geeadd.ee_report.write_json",
    "جياد_ي_ريبورت_اكتب_كسف": "geeadd.ee_report.write_csv",
    "جياد_ي_ريبورت_بروسيس_اسيت": "geeadd.ee_report.process_asset",
    "جياد_ي_ريبورت_جلب_اسيت_اكل": "geeadd.ee_report.get_asset_acl",
    "جياد_ي_ريبورت_سيجنال_هاندلير": "geeadd.ee_report.signal_handler",
    "جياد_ي_ريبورت_قائمة_اسيتس_ريكورسيف": "geeadd.ee_report.list_assets_recursive",
    "جياد_ي_ريبورت_قائمة_اسيتس_ليجاسي": "geeadd.ee_report.list_assets_legacy",
    "جياد_ي_ريبورت_قائمة_اسيتس_موديرن": "geeadd.ee_report.list_assets_modern",
    "جياد_ي_ريبورت_ليجاسي_روتس": "geeadd.ee_report.legacy_roots",
    "جياد_ي_ريبورت_هل_ليجاسي_مسار": "geeadd.ee_report.is_legacy_path",
    "جياد_ي_ريبورت_ي_ريبورت": "geeadd.ee_report.ee_report",
}

GEEADD_CONSTS = {
    "جياد_اب_2_سكريبت_كليبورد_افيلابل": "geeadd.app2script.CLIPBOARD_AVAILABLE",
    "جياد_اكل_تشانجير_ASSET_TYPE_IMAGE": "geeadd.acl_changer.ASSET_TYPE_IMAGE",
    "جياد_اكل_تشانجير_ASSET_TYPE_IMAGE_كوليكتيون": "geeadd.acl_changer.ASSET_TYPE_IMAGE_COLLECTION",
    "جياد_اكل_تشانجير_ASSET_TYPE_TABLE": "geeadd.acl_changer.ASSET_TYPE_TABLE",
    "جياد_اكل_تشانجير_ASSET_TYPE_فولدير": "geeadd.acl_changer.ASSET_TYPE_FOLDER",
    "جياد_اكل_تشانجير_ASSET_TYPE_فيتور_VIEW": "geeadd.acl_changer.ASSET_TYPE_FEATURE_VIEW",
    "جياد_كولور_بريوير_بيبيركليب_افيلابل": "geeadd.color_brewer.PYPERCLIP_AVAILABLE",
    "جياد_ي_بروجيكتس_داش_كولورس_BLUE": "geeadd.ee_projects_dash.Colors.BLUE",
    "جياد_ي_بروجيكتس_داش_كولورس_BOLD": "geeadd.ee_projects_dash.Colors.BOLD",
    "جياد_ي_بروجيكتس_داش_كولورس_CYAN": "geeadd.ee_projects_dash.Colors.CYAN",
    "جياد_ي_بروجيكتس_داش_كولورس_GREEN": "geeadd.ee_projects_dash.Colors.GREEN",
    "جياد_ي_بروجيكتس_داش_كولورس_RED": "geeadd.ee_projects_dash.Colors.RED",
    "جياد_ي_بروجيكتس_داش_كولورس_RESET": "geeadd.ee_projects_dash.Colors.RESET",
    "جياد_ي_بروجيكتس_داش_كولورس_يلو": "geeadd.ee_projects_dash.Colors.YELLOW",
    "جياد_ي_بروجيكتس_كولورس_BLUE": "geeadd.ee_projects.Colors.BLUE",
    "جياد_ي_بروجيكتس_كولورس_BOLD": "geeadd.ee_projects.Colors.BOLD",
    "جياد_ي_بروجيكتس_كولورس_CYAN": "geeadd.ee_projects.Colors.CYAN",
    "جياد_ي_بروجيكتس_كولورس_GREEN": "geeadd.ee_projects.Colors.GREEN",
    "جياد_ي_بروجيكتس_كولورس_RED": "geeadd.ee_projects.Colors.RED",
    "جياد_ي_بروجيكتس_كولورس_RESET": "geeadd.ee_projects.Colors.RESET",
    "جياد_ي_بروجيكتس_كولورس_يلو": "geeadd.ee_projects.Colors.YELLOW",
}

IMPORT_MODULES = ['geeadd', 'geeadd.acl_changer', 'geeadd.app2script', 'geeadd.batch_copy', 'geeadd.batch_delete', 'geeadd.batch_mover', 'geeadd.color_brewer', 'geeadd.ee_asset_info', 'geeadd.ee_del_meta', 'geeadd.ee_projects', 'geeadd.ee_projects_dash', 'geeadd.ee_report', 'geeadd.search_fast']
IMPORT_CHECK = r"(?<![\w.])(?:geeadd)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GEEADD_HELP = [
    "# geeadd - مكتبة geeadd للغة APL",
]

_GEEADD_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _geeadd_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GEEADD_CONSTS:
        return GEEADD_CONSTS[word]
    if word in GEEADD_FUNCS:
        return GEEADD_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GEEADD_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GEEADD_TOKEN.sub(_geeadd_replace, text)
