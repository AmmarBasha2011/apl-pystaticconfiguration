Last updated: 2026-12-08

# مكتبة pystaticconfiguration للغة APL

مكتبة staticconf للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `staticconf`.

## التثبيت

```
عمار مكتبة تحميل pystaticconfiguration
```

أو من داخل مشروعك:

```apl
استورد staticconf
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `staticconf`، فلازم تكون متسطبة:

```
pip install PyStaticConfiguration
```

## الكلمات اللي بتضيفها

**134 عنصراً عربياً** (الدوال: 132، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ستاتيكونف_إعداد_I_كومباراتور` | `staticconf.config.IComparator` | دالة |
| `ستاتيكونف_إعداد_I_كومباراتور_يملك_تشانجيد` | `staticconf.config.IComparator.has_changed` | دالة |
| `ستاتيكونف_إعداد_MD_5_كومباراتور` | `staticconf.config.MD5Comparator` | دالة |
| `ستاتيكونف_إعداد_MD_5_كومباراتور_جلب_هاشيس` | `staticconf.config.MD5Comparator.get_hashes` | دالة |
| `ستاتيكونف_إعداد_MD_5_كومباراتور_يملك_تشانجيد` | `staticconf.config.MD5Comparator.has_changed` | دالة |
| `ستاتيكونف_إعداد_M_وقت_كومباراتور` | `staticconf.config.MTimeComparator` | دالة |
| `ستاتيكونف_إعداد_M_وقت_كومباراتور_يملك_تشانجيد` | `staticconf.config.MTimeComparator.has_changed` | دالة |
| `ستاتيكونف_إعداد_إعداد_جلب_قيمة` | `staticconf.config.ConfigGetValue` | دالة |
| `ستاتيكونف_إعداد_إعداد_طبّق` | `staticconf.config.ConfigMap` | دالة |
| `ستاتيكونف_إعداد_إعداد_طبّق_جلب` | `staticconf.config.ConfigMap.get` | دالة |
| `ستاتيكونف_إعداد_إعداد_فاكاد` | `staticconf.config.ConfigFacade` | دالة |
| `ستاتيكونف_إعداد_إعداد_فاكاد_أضف_رد_نداء` | `staticconf.config.ConfigFacade.add_callback` | دالة |
| `ستاتيكونف_إعداد_إعداد_فاكاد_حمّل` | `staticconf.config.ConfigFacade.load` | دالة |
| `ستاتيكونف_إعداد_إعداد_فاكاد_ريلود_يف_تشانجيد` | `staticconf.config.ConfigFacade.reload_if_changed` | دالة |
| `ستاتيكونف_إعداد_إعداد_ناميسباك` | `staticconf.config.ConfigNamespace` | دالة |
| `ستاتيكونف_إعداد_إعداد_ناميسباك_ابلي_إعداد_بيانات` | `staticconf.config.ConfigNamespace.apply_config_data` | دالة |
| `ستاتيكونف_إعداد_إعداد_ناميسباك_امسح` | `staticconf.config.ConfigNamespace.clear` | دالة |
| `ستاتيكونف_إعداد_إعداد_ناميسباك_جلب` | `staticconf.config.ConfigNamespace.get` | دالة |
| `ستاتيكونف_إعداد_إعداد_ناميسباك_جلب_إعداد_قاموس` | `staticconf.config.ConfigNamespace.get_config_dict` | دالة |
| `ستاتيكونف_إعداد_إعداد_ناميسباك_جلب_إعداد_قيم` | `staticconf.config.ConfigNamespace.get_config_values` | دالة |
| `ستاتيكونف_إعداد_إعداد_ناميسباك_جلب_اسم` | `staticconf.config.ConfigNamespace.get_name` | دالة |
| `ستاتيكونف_إعداد_إعداد_ناميسباك_جلب_قيمة_بروكسيس` | `staticconf.config.ConfigNamespace.get_value_proxies` | دالة |
| `ستاتيكونف_إعداد_إعداد_ناميسباك_جلب_كنون_مفاتيح` | `staticconf.config.ConfigNamespace.get_known_keys` | دالة |
| `ستاتيكونف_إعداد_إعداد_ناميسباك_حدّث_قيم` | `staticconf.config.ConfigNamespace.update_values` | دالة |
| `ستاتيكونف_إعداد_إعداد_ناميسباك_ريجيستير_بروكسي` | `staticconf.config.ConfigNamespace.register_proxy` | دالة |
| `ستاتيكونف_إعداد_إعداد_ناميسباك_فاليدات_مفاتيح` | `staticconf.config.ConfigNamespace.validate_keys` | دالة |
| `ستاتيكونف_إعداد_إعداد_ناميسباك_يملك_دوبليكات_مفاتيح` | `staticconf.config.ConfigNamespace.has_duplicate_keys` | دالة |
| `ستاتيكونف_إعداد_إعداد_هيلب` | `staticconf.config.ConfigHelp` | دالة |
| `ستاتيكونف_إعداد_إعداد_هيلب_أضف` | `staticconf.config.ConfigHelp.add` | دالة |
| `ستاتيكونف_إعداد_إعداد_هيلب_امسح` | `staticconf.config.ConfigHelp.clear` | دالة |
| `ستاتيكونف_إعداد_إعداد_هيلب_عرض_هيلب` | `staticconf.config.ConfigHelp.view_help` | دالة |
| `ستاتيكونف_إعداد_احذف_حسب_مفاتيح` | `staticconf.config.remove_by_keys` | دالة |
| `ستاتيكونف_إعداد_اسم_فاكتوري` | `staticconf.config.NameFactory` | دالة |
| `ستاتيكونف_إعداد_اسم_فاكتوري_جلب_اسم` | `staticconf.config.NameFactory.get_name` | دالة |
| `ستاتيكونف_إعداد_اسم_فاكتوري_جلب_قائمة_من_اسم` | `staticconf.config.NameFactory.get_list_of_name` | دالة |
| `ستاتيكونف_إعداد_بويلد_كومبار_فونك` | `staticconf.config.build_compare_func` | دالة |
| `ستاتيكونف_إعداد_بويلد_لودير_كالابل` | `staticconf.config.build_loader_callable` | دالة |
| `ستاتيكونف_إعداد_جلب_ناميسباسيس_فروم_ناميس` | `staticconf.config.get_namespaces_from_names` | دالة |
| `ستاتيكونف_إعداد_جلب_ناميسباك` | `staticconf.config.get_namespace` | دالة |
| `ستاتيكونف_إعداد_حمّل_فونك` | `staticconf.config.LoadFunc` | دالة |
| `ستاتيكونف_إعداد_ريلود` | `staticconf.config.reload` | دالة |
| `ستاتيكونف_إعداد_ريلود_رد_نداء_سلسلة` | `staticconf.config.ReloadCallbackChain` | دالة |
| `ستاتيكونف_إعداد_ريلود_رد_نداء_سلسلة_أضف` | `staticconf.config.ReloadCallbackChain.add` | دالة |
| `ستاتيكونف_إعداد_ريلود_رد_نداء_سلسلة_احذف` | `staticconf.config.ReloadCallbackChain.remove` | دالة |
| `ستاتيكونف_إعداد_ريلودير` | `staticconf.config.Reloader` | دالة |
| `ستاتيكونف_إعداد_ريلودير_أضف` | `staticconf.config.Reloader.add` | دالة |
| `ستاتيكونف_إعداد_ريلودير_احذف` | `staticconf.config.Reloader.remove` | دالة |
| `ستاتيكونف_إعداد_فاليدات` | `staticconf.config.validate` | دالة |
| `ستاتيكونف_إعداد_كونفيجوراتيون_واتشير` | `staticconf.config.ConfigurationWatcher` | دالة |
| `ستاتيكونف_إعداد_كونفيجوراتيون_واتشير_جلب_ريلودير` | `staticconf.config.ConfigurationWatcher.get_reloader` | دالة |
| `ستاتيكونف_إعداد_كونفيجوراتيون_واتشير_جلب_فيلينام_قائمة` | `staticconf.config.ConfigurationWatcher.get_filename_list` | دالة |
| `ستاتيكونف_إعداد_كونفيجوراتيون_واتشير_حمّل_إعداد` | `staticconf.config.ConfigurationWatcher.load_config` | دالة |
| `ستاتيكونف_إعداد_كونفيجوراتيون_واتشير_ريلود` | `staticconf.config.ConfigurationWatcher.reload` | دالة |
| `ستاتيكونف_إعداد_كونفيجوراتيون_واتشير_ريلود_يف_تشانجيد` | `staticconf.config.ConfigurationWatcher.reload_if_changed` | دالة |
| `ستاتيكونف_إعداد_كونفيجوراتيون_واتشير_ملف_موديفيد` | `staticconf.config.ConfigurationWatcher.file_modified` | دالة |
| `ستاتيكونف_إعداد_مفتاح_ديسكريبتيون` | `staticconf.config.KeyDescription` | دالة |
| `ستاتيكونف_إعداد_يملك_دوبليكات_مفاتيح` | `staticconf.config.has_duplicate_keys` | دالة |
| `ستاتيكونف_إعداد_ينود_كومباراتور` | `staticconf.config.InodeComparator` | دالة |
| `ستاتيكونف_إعداد_ينود_كومباراتور_جلب_ينوديس` | `staticconf.config.InodeComparator.get_inodes` | دالة |
| `ستاتيكونف_إعداد_ينود_كومباراتور_يملك_تشانجيد` | `staticconf.config.InodeComparator.has_changed` | دالة |
| `ستاتيكونف_بروكسي_بويلد_كلاس_ديف` | `staticconf.proxy.build_class_def` | دالة |
| `ستاتيكونف_بروكسي_ذاكرة_مؤقتة_اس_فيلد` | `staticconf.proxy.cache_as_field` | دالة |
| `ستاتيكونف_بروكسي_قيمة_بروكسي` | `staticconf.proxy.ValueProxy` | دالة |
| `ستاتيكونف_بروكسي_قيمة_بروكسي_جلب_قيمة` | `staticconf.proxy.ValueProxy.get_value` | دالة |
| `ستاتيكونف_بروكسي_قيمة_بروكسي_جلب_كلاس_ديف` | `staticconf.proxy.ValueProxy.get_class_def` | دالة |
| `ستاتيكونف_بروكسي_قيمة_بروكسي_ريسيت` | `staticconf.proxy.ValueProxy.reset` | دالة |
| `ستاتيكونف_بروكسي_ونديف_توكين_نوع` | `staticconf.proxy.UndefTokenType` | دالة |
| `ستاتيكونف_بروكسي_يدينتيتي` | `staticconf.proxy.identity` | دالة |
| `ستاتيكونف_بروكسي_يكستراكت_قيمة` | `staticconf.proxy.extract_value` | دالة |
| `ستاتيكونف_جيتيرس_بروكسي_فاكتوري` | `staticconf.getters.ProxyFactory` | دالة |
| `ستاتيكونف_جيتيرس_بروكسي_فاكتوري_بويلد` | `staticconf.getters.ProxyFactory.build` | دالة |
| `ستاتيكونف_جيتيرس_بويلد_جيتير` | `staticconf.getters.build_getter` | دالة |
| `ستاتيكونف_جيتيرس_جيتير_اسم_فاكتوري` | `staticconf.getters.GetterNameFactory` | دالة |
| `ستاتيكونف_جيتيرس_جيتير_اسم_فاكتوري_جلب_اسم` | `staticconf.getters.GetterNameFactory.get_name` | دالة |
| `ستاتيكونف_جيتيرس_جيتير_اسم_فاكتوري_جلب_قائمة_من_اسم` | `staticconf.getters.GetterNameFactory.get_list_of_name` | دالة |
| `ستاتيكونف_جيتيرس_ريجيستير_قيمة_بروكسي` | `staticconf.getters.register_value_proxy` | دالة |
| `ستاتيكونف_ريديرس_اسم_فاكتوري` | `staticconf.readers.NameFactory` | دالة |
| `ستاتيكونف_ريديرس_اسم_فاكتوري_جلب_اسم` | `staticconf.readers.NameFactory.get_name` | دالة |
| `ستاتيكونف_ريديرس_اسم_فاكتوري_جلب_قائمة_من_اسم` | `staticconf.readers.NameFactory.get_list_of_name` | دالة |
| `ستاتيكونف_ريديرس_بويلد_اكسيسور_نوع` | `staticconf.readers.build_accessor_type` | دالة |
| `ستاتيكونف_ريديرس_بويلد_ريدير` | `staticconf.readers.build_reader` | دالة |
| `ستاتيكونف_ريديرس_جلب_كل_اكسيسورس` | `staticconf.readers.get_all_accessors` | دالة |
| `ستاتيكونف_ريديرس_ريدير_اسم_فاكتوري` | `staticconf.readers.ReaderNameFactory` | دالة |
| `ستاتيكونف_ريديرس_ريدير_اسم_فاكتوري_جلب_اسم` | `staticconf.readers.ReaderNameFactory.get_name` | دالة |
| `ستاتيكونف_ريديرس_ريدير_اسم_فاكتوري_جلب_قائمة_من_اسم` | `staticconf.readers.ReaderNameFactory.get_list_of_name` | دالة |
| `ستاتيكونف_ريديرس_ناميسباك_اكسيسور` | `staticconf.readers.NamespaceAccessor` | دالة |
| `ستاتيكونف_ريديرس_ناميسباك_اكسيسور_جلب_ميثودس` | `staticconf.readers.NamespaceAccessor.get_methods` | دالة |
| `ستاتيكونف_ستشيما_بويلد_بروبيرتي` | `staticconf.schema.build_property` | دالة |
| `ستاتيكونف_ستشيما_بويلد_قيمة_نوع` | `staticconf.schema.build_value_type` | دالة |
| `ستاتيكونف_ستشيما_ستشيما` | `staticconf.schema.Schema` | دالة |
| `ستاتيكونف_ستشيما_ستشيما_ميتا` | `staticconf.schema.SchemaMeta` | دالة |
| `ستاتيكونف_ستشيما_ستشيما_ميتا_بويلد_اتريبوتيس` | `staticconf.schema.SchemaMeta.build_attributes` | دالة |
| `ستاتيكونف_ستشيما_ستشيما_ميتا_جلب_ناميسباك` | `staticconf.schema.SchemaMeta.get_namespace` | دالة |
| `ستاتيكونف_ستشيما_قيمة_توكين` | `staticconf.schema.ValueToken` | دالة |
| `ستاتيكونف_ستشيما_قيمة_توكين_جلب_قيمة` | `staticconf.schema.ValueToken.get_value` | دالة |
| `ستاتيكونف_ستشيما_قيمة_توكين_ريسيت` | `staticconf.schema.ValueToken.reset` | دالة |
| `ستاتيكونف_ستشيما_قيمة_توكين_فروم_ديفينيتيون` | `staticconf.schema.ValueToken.from_definition` | دالة |
| `ستاتيكونف_ستشيما_قيمة_نوع_ديفينيتيون` | `staticconf.schema.ValueTypeDefinition` | دالة |
| `ستاتيكونف_فاليداتيون_بويلد_طبّق_نوع_فاليداتور` | `staticconf.validation.build_map_type_validator` | دالة |
| `ستاتيكونف_فاليداتيون_بويلد_قائمة_نوع_فاليداتور` | `staticconf.validation.build_list_type_validator` | دالة |
| `ستاتيكونف_فاليداتيون_جلب_فاليداتورس` | `staticconf.validation.get_validators` | دالة |
| `ستاتيكونف_فاليداتيون_فاليدات_أي` | `staticconf.validation.validate_any` | دالة |
| `ستاتيكونف_فاليداتيون_فاليدات_تاريخ` | `staticconf.validation.validate_date` | دالة |
| `ستاتيكونف_فاليداتيون_فاليدات_تاريخ_ووقت` | `staticconf.validation.validate_datetime` | دالة |
| `ستاتيكونف_فاليداتيون_فاليدات_ريجيكس` | `staticconf.validation.validate_regex` | دالة |
| `ستاتيكونف_فاليداتيون_فاليدات_سجل_ليفيل` | `staticconf.validation.validate_log_level` | دالة |
| `ستاتيكونف_فاليداتيون_فاليدات_صحيح` | `staticconf.validation.validate_int` | دالة |
| `ستاتيكونف_فاليداتيون_فاليدات_صف` | `staticconf.validation.validate_tuple` | دالة |
| `ستاتيكونف_فاليداتيون_فاليدات_ضبط` | `staticconf.validation.validate_set` | دالة |
| `ستاتيكونف_فاليداتيون_فاليدات_عشري` | `staticconf.validation.validate_float` | دالة |
| `ستاتيكونف_فاليداتيون_فاليدات_قائمة` | `staticconf.validation.validate_list` | دالة |
| `ستاتيكونف_فاليداتيون_فاليدات_منطقي` | `staticconf.validation.validate_bool` | دالة |
| `ستاتيكونف_فاليداتيون_فاليدات_نص` | `staticconf.validation.validate_string` | دالة |
| `ستاتيكونف_فاليداتيون_فاليدات_نوميريك` | `staticconf.validation.validate_numeric` | دالة |
| `ستاتيكونف_فاليداتيون_فاليدات_وقت` | `staticconf.validation.validate_time` | دالة |
| `ستاتيكونف_لودير_اوتو_لودير` | `staticconf.loader.auto_loader` | دالة |
| `ستاتيكونف_لودير_بروبيرتيس_لودير` | `staticconf.loader.properties_loader` | دالة |
| `ستاتيكونف_لودير_بويلد_لودير` | `staticconf.loader.build_loader` | دالة |
| `ستاتيكونف_لودير_بيثون_لودير` | `staticconf.loader.python_loader` | دالة |
| `ستاتيكونف_لودير_جسون_لودير` | `staticconf.loader.json_loader` | دالة |
| `ستاتيكونف_لودير_حمّل_إعداد_بيانات` | `staticconf.loader.load_config_data` | دالة |
| `ستاتيكونف_لودير_سطّح_قاموس` | `staticconf.loader.flatten_dict` | دالة |
| `ستاتيكونف_لودير_قائمة_لودير` | `staticconf.loader.list_loader` | دالة |
| `ستاتيكونف_لودير_كسمل_لودير` | `staticconf.loader.xml_loader` | دالة |
| `ستاتيكونف_لودير_كومبوسيت_كونفيجوراتيون` | `staticconf.loader.CompositeConfiguration` | دالة |
| `ستاتيكونف_لودير_كومبوسيت_كونفيجوراتيون_ألحق` | `staticconf.loader.CompositeConfiguration.append` | دالة |
| `ستاتيكونف_لودير_كومبوسيت_كونفيجوراتيون_حمّل` | `staticconf.loader.CompositeConfiguration.load` | دالة |
| `ستاتيكونف_لودير_وبجيكت_لودير` | `staticconf.loader.object_loader` | دالة |
| `ستاتيكونف_لودير_يامل_لودير` | `staticconf.loader.yaml_loader` | دالة |
| `ستاتيكونف_لودير_يني_ملف_لودير` | `staticconf.loader.ini_file_loader` | دالة |
| `ستاتيكونف_يرورس_فاليداتيون_خطأ` | `staticconf.errors.ValidationError` | دالة |
| `ستاتيكونف_يرورس_كونفيجوراتيون_خطأ` | `staticconf.errors.ConfigurationError` | دالة |
| `ستاتيكونف_إعداد_افتراضي` | `staticconf.config.DEFAULT` | ثابت |
| `ستاتيكونف_بروكسي_TYPE_تشيكينج` | `staticconf.proxy.TYPE_CHECKING` | ثابت |
