Last updated: 2026-12-08

# مكتبة hatch_jupyter_builder للغة APL

مكتبة hatch_jupyter_builder للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `hatch_jupyter_builder`.

## التثبيت

```
عمار مكتبة تحميل hatch_jupyter_builder
```

أو من داخل مشروعك:

```apl
استورد hatch_jupyter_builder
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `hatch_jupyter_builder`، فلازم تكون متسطبة:

```
pip install hatch-jupyter-builder
```

## الكلمات اللي بتضيفها

**30 عنصراً عربياً** (الدوال: 29، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `هاتش_جوبيتير_بويلدير_بلوجين_جوبيتير_بويلد_إعداد` | `hatch_jupyter_builder.plugin.JupyterBuildConfig` | دالة |
| `هاتش_جوبيتير_بويلدير_بلوجين_جوبيتير_بويلد_هوك` | `hatch_jupyter_builder.plugin.JupyterBuildHook` | دالة |
| `هاتش_جوبيتير_بويلدير_بلوجين_جوبيتير_بويلد_هوك_ينيتياليز` | `hatch_jupyter_builder.plugin.JupyterBuildHook.initialize` | دالة |
| `هاتش_جوبيتير_بويلدير_كلي_شغّل` | `hatch_jupyter_builder.cli.run` | دالة |
| `هاتش_جوبيتير_بويلدير_كلي_ماك_بارسير` | `hatch_jupyter_builder.cli.make_parser` | دالة |
| `هاتش_جوبيتير_بويلدير_كومبار_ميجراتيد_كلي_بويلد_ملف` | `hatch_jupyter_builder.compare_migrated.cli.build_file` | دالة |
| `هاتش_جوبيتير_بويلدير_كومبار_ميجراتيد_كلي_جلب_اضمم_ناميس` | `hatch_jupyter_builder.compare_migrated.cli.get_zip_names` | دالة |
| `هاتش_جوبيتير_بويلدير_كومبار_ميجراتيد_كلي_جلب_تار_ناميس` | `hatch_jupyter_builder.compare_migrated.cli.get_tar_names` | دالة |
| `هاتش_جوبيتير_بويلدير_كومبار_ميجراتيد_كلي_شغّل` | `hatch_jupyter_builder.compare_migrated.cli.run` | دالة |
| `هاتش_جوبيتير_بويلدير_كومبار_ميجراتيد_كلي_صفّي_ملف` | `hatch_jupyter_builder.compare_migrated.cli.filter_file` | دالة |
| `هاتش_جوبيتير_بويلدير_كومبار_ميجراتيد_كلي_ماك_بارسير` | `hatch_jupyter_builder.compare_migrated.cli.make_parser` | دالة |
| `هاتش_جوبيتير_بويلدير_كومبار_ميجراتيد_كلي_مين` | `hatch_jupyter_builder.compare_migrated.cli.main` | دالة |
| `هاتش_جوبيتير_بويلدير_ميجرات_كلي_شغّل` | `hatch_jupyter_builder.migrate.cli.run` | دالة |
| `هاتش_جوبيتير_بويلدير_ميجرات_كلي_ماك_بارسير` | `hatch_jupyter_builder.migrate.cli.make_parser` | دالة |
| `هاتش_جوبيتير_بويلدير_ميجرات_كلي_مين` | `hatch_jupyter_builder.migrate.cli.main` | دالة |
| `هاتش_جوبيتير_بويلدير_هوكس_هاتش_ريجيستير_بويلد_هوك` | `hatch_jupyter_builder.hooks.hatch_register_build_hook` | دالة |
| `هاتش_جوبيتير_بويلدير_وتيلس_جلب_بويلد_فونك` | `hatch_jupyter_builder.utils.get_build_func` | دالة |
| `هاتش_جوبيتير_بويلدير_وتيلس_ريكورسيف_متيم` | `hatch_jupyter_builder.utils.recursive_mtime` | دالة |
| `هاتش_جوبيتير_بويلدير_وتيلس_شاولد_سكيب` | `hatch_jupyter_builder.utils.should_skip` | دالة |
| `هاتش_جوبيتير_بويلدير_وتيلس_شغّل` | `hatch_jupyter_builder.utils.run` | دالة |
| `هاتش_جوبيتير_بويلدير_وتيلس_قائمة_2_كمدلين` | `hatch_jupyter_builder.utils.list2cmdline` | دالة |
| `هاتش_جوبيتير_بويلدير_وتيلس_كومبار_ريكورسيف_متيم` | `hatch_jupyter_builder.utils.compare_recursive_mtime` | دالة |
| `هاتش_جوبيتير_بويلدير_وتيلس_متيم` | `hatch_jupyter_builder.utils.mtime` | دالة |
| `هاتش_جوبيتير_بويلدير_وتيلس_نبم_بويلدير` | `hatch_jupyter_builder.utils.npm_builder` | دالة |
| `هاتش_جوبيتير_بويلدير_وتيلس_نورماليز_كمد` | `hatch_jupyter_builder.utils.normalize_cmd` | دالة |
| `هاتش_جوبيتير_بويلدير_وتيلس_نورماليز_كوارجس` | `hatch_jupyter_builder.utils.normalize_kwargs` | دالة |
| `هاتش_جوبيتير_بويلدير_وتيلس_هل_ستال` | `hatch_jupyter_builder.utils.is_stale` | دالة |
| `هاتش_جوبيتير_بويلدير_وتيلس_ينستال_بر_كوميت_هوك` | `hatch_jupyter_builder.utils.install_pre_commit_hook` | دالة |
| `هاتش_جوبيتير_بويلدير_وتيلس_ينسور_تارجيتس` | `hatch_jupyter_builder.utils.ensure_targets` | دالة |
| `هاتش_جوبيتير_بويلدير_بلوجين_جوبيتير_بويلد_هوك_بلوجين_NAME` | `hatch_jupyter_builder.plugin.JupyterBuildHook.PLUGIN_NAME` | ثابت |
