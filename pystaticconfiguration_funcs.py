"""مولّد تلقائياً — مكتبة pystaticconfiguration لـ APL.

مكتبة staticconf للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية staticconf، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYSTATICCONFIGURATION_FUNCS = {
    "ستاتيكونف_إعداد_I_كومباراتور": "staticconf.config.IComparator",
    "ستاتيكونف_إعداد_I_كومباراتور_يملك_تشانجيد": "staticconf.config.IComparator.has_changed",
    "ستاتيكونف_إعداد_MD_5_كومباراتور": "staticconf.config.MD5Comparator",
    "ستاتيكونف_إعداد_MD_5_كومباراتور_جلب_هاشيس": "staticconf.config.MD5Comparator.get_hashes",
    "ستاتيكونف_إعداد_MD_5_كومباراتور_يملك_تشانجيد": "staticconf.config.MD5Comparator.has_changed",
    "ستاتيكونف_إعداد_M_وقت_كومباراتور": "staticconf.config.MTimeComparator",
    "ستاتيكونف_إعداد_M_وقت_كومباراتور_يملك_تشانجيد": "staticconf.config.MTimeComparator.has_changed",
    "ستاتيكونف_إعداد_إعداد_جلب_قيمة": "staticconf.config.ConfigGetValue",
    "ستاتيكونف_إعداد_إعداد_طبّق": "staticconf.config.ConfigMap",
    "ستاتيكونف_إعداد_إعداد_طبّق_جلب": "staticconf.config.ConfigMap.get",
    "ستاتيكونف_إعداد_إعداد_فاكاد": "staticconf.config.ConfigFacade",
    "ستاتيكونف_إعداد_إعداد_فاكاد_أضف_رد_نداء": "staticconf.config.ConfigFacade.add_callback",
    "ستاتيكونف_إعداد_إعداد_فاكاد_حمّل": "staticconf.config.ConfigFacade.load",
    "ستاتيكونف_إعداد_إعداد_فاكاد_ريلود_يف_تشانجيد": "staticconf.config.ConfigFacade.reload_if_changed",
    "ستاتيكونف_إعداد_إعداد_ناميسباك": "staticconf.config.ConfigNamespace",
    "ستاتيكونف_إعداد_إعداد_ناميسباك_ابلي_إعداد_بيانات": "staticconf.config.ConfigNamespace.apply_config_data",
    "ستاتيكونف_إعداد_إعداد_ناميسباك_امسح": "staticconf.config.ConfigNamespace.clear",
    "ستاتيكونف_إعداد_إعداد_ناميسباك_جلب": "staticconf.config.ConfigNamespace.get",
    "ستاتيكونف_إعداد_إعداد_ناميسباك_جلب_إعداد_قاموس": "staticconf.config.ConfigNamespace.get_config_dict",
    "ستاتيكونف_إعداد_إعداد_ناميسباك_جلب_إعداد_قيم": "staticconf.config.ConfigNamespace.get_config_values",
    "ستاتيكونف_إعداد_إعداد_ناميسباك_جلب_اسم": "staticconf.config.ConfigNamespace.get_name",
    "ستاتيكونف_إعداد_إعداد_ناميسباك_جلب_قيمة_بروكسيس": "staticconf.config.ConfigNamespace.get_value_proxies",
    "ستاتيكونف_إعداد_إعداد_ناميسباك_جلب_كنون_مفاتيح": "staticconf.config.ConfigNamespace.get_known_keys",
    "ستاتيكونف_إعداد_إعداد_ناميسباك_حدّث_قيم": "staticconf.config.ConfigNamespace.update_values",
    "ستاتيكونف_إعداد_إعداد_ناميسباك_ريجيستير_بروكسي": "staticconf.config.ConfigNamespace.register_proxy",
    "ستاتيكونف_إعداد_إعداد_ناميسباك_فاليدات_مفاتيح": "staticconf.config.ConfigNamespace.validate_keys",
    "ستاتيكونف_إعداد_إعداد_ناميسباك_يملك_دوبليكات_مفاتيح": "staticconf.config.ConfigNamespace.has_duplicate_keys",
    "ستاتيكونف_إعداد_إعداد_هيلب": "staticconf.config.ConfigHelp",
    "ستاتيكونف_إعداد_إعداد_هيلب_أضف": "staticconf.config.ConfigHelp.add",
    "ستاتيكونف_إعداد_إعداد_هيلب_امسح": "staticconf.config.ConfigHelp.clear",
    "ستاتيكونف_إعداد_إعداد_هيلب_عرض_هيلب": "staticconf.config.ConfigHelp.view_help",
    "ستاتيكونف_إعداد_احذف_حسب_مفاتيح": "staticconf.config.remove_by_keys",
    "ستاتيكونف_إعداد_اسم_فاكتوري": "staticconf.config.NameFactory",
    "ستاتيكونف_إعداد_اسم_فاكتوري_جلب_اسم": "staticconf.config.NameFactory.get_name",
    "ستاتيكونف_إعداد_اسم_فاكتوري_جلب_قائمة_من_اسم": "staticconf.config.NameFactory.get_list_of_name",
    "ستاتيكونف_إعداد_بويلد_كومبار_فونك": "staticconf.config.build_compare_func",
    "ستاتيكونف_إعداد_بويلد_لودير_كالابل": "staticconf.config.build_loader_callable",
    "ستاتيكونف_إعداد_جلب_ناميسباسيس_فروم_ناميس": "staticconf.config.get_namespaces_from_names",
    "ستاتيكونف_إعداد_جلب_ناميسباك": "staticconf.config.get_namespace",
    "ستاتيكونف_إعداد_حمّل_فونك": "staticconf.config.LoadFunc",
    "ستاتيكونف_إعداد_ريلود": "staticconf.config.reload",
    "ستاتيكونف_إعداد_ريلود_رد_نداء_سلسلة": "staticconf.config.ReloadCallbackChain",
    "ستاتيكونف_إعداد_ريلود_رد_نداء_سلسلة_أضف": "staticconf.config.ReloadCallbackChain.add",
    "ستاتيكونف_إعداد_ريلود_رد_نداء_سلسلة_احذف": "staticconf.config.ReloadCallbackChain.remove",
    "ستاتيكونف_إعداد_ريلودير": "staticconf.config.Reloader",
    "ستاتيكونف_إعداد_ريلودير_أضف": "staticconf.config.Reloader.add",
    "ستاتيكونف_إعداد_ريلودير_احذف": "staticconf.config.Reloader.remove",
    "ستاتيكونف_إعداد_فاليدات": "staticconf.config.validate",
    "ستاتيكونف_إعداد_كونفيجوراتيون_واتشير": "staticconf.config.ConfigurationWatcher",
    "ستاتيكونف_إعداد_كونفيجوراتيون_واتشير_جلب_ريلودير": "staticconf.config.ConfigurationWatcher.get_reloader",
    "ستاتيكونف_إعداد_كونفيجوراتيون_واتشير_جلب_فيلينام_قائمة": "staticconf.config.ConfigurationWatcher.get_filename_list",
    "ستاتيكونف_إعداد_كونفيجوراتيون_واتشير_حمّل_إعداد": "staticconf.config.ConfigurationWatcher.load_config",
    "ستاتيكونف_إعداد_كونفيجوراتيون_واتشير_ريلود": "staticconf.config.ConfigurationWatcher.reload",
    "ستاتيكونف_إعداد_كونفيجوراتيون_واتشير_ريلود_يف_تشانجيد": "staticconf.config.ConfigurationWatcher.reload_if_changed",
    "ستاتيكونف_إعداد_كونفيجوراتيون_واتشير_ملف_موديفيد": "staticconf.config.ConfigurationWatcher.file_modified",
    "ستاتيكونف_إعداد_مفتاح_ديسكريبتيون": "staticconf.config.KeyDescription",
    "ستاتيكونف_إعداد_يملك_دوبليكات_مفاتيح": "staticconf.config.has_duplicate_keys",
    "ستاتيكونف_إعداد_ينود_كومباراتور": "staticconf.config.InodeComparator",
    "ستاتيكونف_إعداد_ينود_كومباراتور_جلب_ينوديس": "staticconf.config.InodeComparator.get_inodes",
    "ستاتيكونف_إعداد_ينود_كومباراتور_يملك_تشانجيد": "staticconf.config.InodeComparator.has_changed",
    "ستاتيكونف_بروكسي_بويلد_كلاس_ديف": "staticconf.proxy.build_class_def",
    "ستاتيكونف_بروكسي_ذاكرة_مؤقتة_اس_فيلد": "staticconf.proxy.cache_as_field",
    "ستاتيكونف_بروكسي_قيمة_بروكسي": "staticconf.proxy.ValueProxy",
    "ستاتيكونف_بروكسي_قيمة_بروكسي_جلب_قيمة": "staticconf.proxy.ValueProxy.get_value",
    "ستاتيكونف_بروكسي_قيمة_بروكسي_جلب_كلاس_ديف": "staticconf.proxy.ValueProxy.get_class_def",
    "ستاتيكونف_بروكسي_قيمة_بروكسي_ريسيت": "staticconf.proxy.ValueProxy.reset",
    "ستاتيكونف_بروكسي_ونديف_توكين_نوع": "staticconf.proxy.UndefTokenType",
    "ستاتيكونف_بروكسي_يدينتيتي": "staticconf.proxy.identity",
    "ستاتيكونف_بروكسي_يكستراكت_قيمة": "staticconf.proxy.extract_value",
    "ستاتيكونف_جيتيرس_بروكسي_فاكتوري": "staticconf.getters.ProxyFactory",
    "ستاتيكونف_جيتيرس_بروكسي_فاكتوري_بويلد": "staticconf.getters.ProxyFactory.build",
    "ستاتيكونف_جيتيرس_بويلد_جيتير": "staticconf.getters.build_getter",
    "ستاتيكونف_جيتيرس_جيتير_اسم_فاكتوري": "staticconf.getters.GetterNameFactory",
    "ستاتيكونف_جيتيرس_جيتير_اسم_فاكتوري_جلب_اسم": "staticconf.getters.GetterNameFactory.get_name",
    "ستاتيكونف_جيتيرس_جيتير_اسم_فاكتوري_جلب_قائمة_من_اسم": "staticconf.getters.GetterNameFactory.get_list_of_name",
    "ستاتيكونف_جيتيرس_ريجيستير_قيمة_بروكسي": "staticconf.getters.register_value_proxy",
    "ستاتيكونف_ريديرس_اسم_فاكتوري": "staticconf.readers.NameFactory",
    "ستاتيكونف_ريديرس_اسم_فاكتوري_جلب_اسم": "staticconf.readers.NameFactory.get_name",
    "ستاتيكونف_ريديرس_اسم_فاكتوري_جلب_قائمة_من_اسم": "staticconf.readers.NameFactory.get_list_of_name",
    "ستاتيكونف_ريديرس_بويلد_اكسيسور_نوع": "staticconf.readers.build_accessor_type",
    "ستاتيكونف_ريديرس_بويلد_ريدير": "staticconf.readers.build_reader",
    "ستاتيكونف_ريديرس_جلب_كل_اكسيسورس": "staticconf.readers.get_all_accessors",
    "ستاتيكونف_ريديرس_ريدير_اسم_فاكتوري": "staticconf.readers.ReaderNameFactory",
    "ستاتيكونف_ريديرس_ريدير_اسم_فاكتوري_جلب_اسم": "staticconf.readers.ReaderNameFactory.get_name",
    "ستاتيكونف_ريديرس_ريدير_اسم_فاكتوري_جلب_قائمة_من_اسم": "staticconf.readers.ReaderNameFactory.get_list_of_name",
    "ستاتيكونف_ريديرس_ناميسباك_اكسيسور": "staticconf.readers.NamespaceAccessor",
    "ستاتيكونف_ريديرس_ناميسباك_اكسيسور_جلب_ميثودس": "staticconf.readers.NamespaceAccessor.get_methods",
    "ستاتيكونف_ستشيما_بويلد_بروبيرتي": "staticconf.schema.build_property",
    "ستاتيكونف_ستشيما_بويلد_قيمة_نوع": "staticconf.schema.build_value_type",
    "ستاتيكونف_ستشيما_ستشيما": "staticconf.schema.Schema",
    "ستاتيكونف_ستشيما_ستشيما_ميتا": "staticconf.schema.SchemaMeta",
    "ستاتيكونف_ستشيما_ستشيما_ميتا_بويلد_اتريبوتيس": "staticconf.schema.SchemaMeta.build_attributes",
    "ستاتيكونف_ستشيما_ستشيما_ميتا_جلب_ناميسباك": "staticconf.schema.SchemaMeta.get_namespace",
    "ستاتيكونف_ستشيما_قيمة_توكين": "staticconf.schema.ValueToken",
    "ستاتيكونف_ستشيما_قيمة_توكين_جلب_قيمة": "staticconf.schema.ValueToken.get_value",
    "ستاتيكونف_ستشيما_قيمة_توكين_ريسيت": "staticconf.schema.ValueToken.reset",
    "ستاتيكونف_ستشيما_قيمة_توكين_فروم_ديفينيتيون": "staticconf.schema.ValueToken.from_definition",
    "ستاتيكونف_ستشيما_قيمة_نوع_ديفينيتيون": "staticconf.schema.ValueTypeDefinition",
    "ستاتيكونف_فاليداتيون_بويلد_طبّق_نوع_فاليداتور": "staticconf.validation.build_map_type_validator",
    "ستاتيكونف_فاليداتيون_بويلد_قائمة_نوع_فاليداتور": "staticconf.validation.build_list_type_validator",
    "ستاتيكونف_فاليداتيون_جلب_فاليداتورس": "staticconf.validation.get_validators",
    "ستاتيكونف_فاليداتيون_فاليدات_أي": "staticconf.validation.validate_any",
    "ستاتيكونف_فاليداتيون_فاليدات_تاريخ": "staticconf.validation.validate_date",
    "ستاتيكونف_فاليداتيون_فاليدات_تاريخ_ووقت": "staticconf.validation.validate_datetime",
    "ستاتيكونف_فاليداتيون_فاليدات_ريجيكس": "staticconf.validation.validate_regex",
    "ستاتيكونف_فاليداتيون_فاليدات_سجل_ليفيل": "staticconf.validation.validate_log_level",
    "ستاتيكونف_فاليداتيون_فاليدات_صحيح": "staticconf.validation.validate_int",
    "ستاتيكونف_فاليداتيون_فاليدات_صف": "staticconf.validation.validate_tuple",
    "ستاتيكونف_فاليداتيون_فاليدات_ضبط": "staticconf.validation.validate_set",
    "ستاتيكونف_فاليداتيون_فاليدات_عشري": "staticconf.validation.validate_float",
    "ستاتيكونف_فاليداتيون_فاليدات_قائمة": "staticconf.validation.validate_list",
    "ستاتيكونف_فاليداتيون_فاليدات_منطقي": "staticconf.validation.validate_bool",
    "ستاتيكونف_فاليداتيون_فاليدات_نص": "staticconf.validation.validate_string",
    "ستاتيكونف_فاليداتيون_فاليدات_نوميريك": "staticconf.validation.validate_numeric",
    "ستاتيكونف_فاليداتيون_فاليدات_وقت": "staticconf.validation.validate_time",
    "ستاتيكونف_لودير_اوتو_لودير": "staticconf.loader.auto_loader",
    "ستاتيكونف_لودير_بروبيرتيس_لودير": "staticconf.loader.properties_loader",
    "ستاتيكونف_لودير_بويلد_لودير": "staticconf.loader.build_loader",
    "ستاتيكونف_لودير_بيثون_لودير": "staticconf.loader.python_loader",
    "ستاتيكونف_لودير_جسون_لودير": "staticconf.loader.json_loader",
    "ستاتيكونف_لودير_حمّل_إعداد_بيانات": "staticconf.loader.load_config_data",
    "ستاتيكونف_لودير_سطّح_قاموس": "staticconf.loader.flatten_dict",
    "ستاتيكونف_لودير_قائمة_لودير": "staticconf.loader.list_loader",
    "ستاتيكونف_لودير_كسمل_لودير": "staticconf.loader.xml_loader",
    "ستاتيكونف_لودير_كومبوسيت_كونفيجوراتيون": "staticconf.loader.CompositeConfiguration",
    "ستاتيكونف_لودير_كومبوسيت_كونفيجوراتيون_ألحق": "staticconf.loader.CompositeConfiguration.append",
    "ستاتيكونف_لودير_كومبوسيت_كونفيجوراتيون_حمّل": "staticconf.loader.CompositeConfiguration.load",
    "ستاتيكونف_لودير_وبجيكت_لودير": "staticconf.loader.object_loader",
    "ستاتيكونف_لودير_يامل_لودير": "staticconf.loader.yaml_loader",
    "ستاتيكونف_لودير_يني_ملف_لودير": "staticconf.loader.ini_file_loader",
    "ستاتيكونف_يرورس_فاليداتيون_خطأ": "staticconf.errors.ValidationError",
    "ستاتيكونف_يرورس_كونفيجوراتيون_خطأ": "staticconf.errors.ConfigurationError",
}

PYSTATICCONFIGURATION_CONSTS = {
    "ستاتيكونف_إعداد_افتراضي": "staticconf.config.DEFAULT",
    "ستاتيكونف_بروكسي_TYPE_تشيكينج": "staticconf.proxy.TYPE_CHECKING",
}

IMPORT_MODULES = ['staticconf', 'staticconf.config', 'staticconf.errors', 'staticconf.getters', 'staticconf.loader', 'staticconf.proxy', 'staticconf.readers', 'staticconf.schema', 'staticconf.validation']
IMPORT_CHECK = r"(?<![\w.])(?:staticconf)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYSTATICCONFIGURATION_HELP = [
    "# pystaticconfiguration - مكتبة staticconf للغة APL",
]

_PYSTATICCONFIGURATION_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pystaticconfiguration_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYSTATICCONFIGURATION_CONSTS:
        return PYSTATICCONFIGURATION_CONSTS[word]
    if word in PYSTATICCONFIGURATION_FUNCS:
        return PYSTATICCONFIGURATION_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYSTATICCONFIGURATION_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYSTATICCONFIGURATION_TOKEN.sub(_pystaticconfiguration_replace, text)
