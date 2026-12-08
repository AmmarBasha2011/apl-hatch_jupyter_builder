"""مولّد تلقائياً — مكتبة hatch_jupyter_builder لـ APL.

مكتبة hatch_jupyter_builder للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية hatch_jupyter_builder، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

HATCH_JUPYTER_BUILDER_FUNCS = {
    "هاتش_جوبيتير_بويلدير_بلوجين_جوبيتير_بويلد_إعداد": "hatch_jupyter_builder.plugin.JupyterBuildConfig",
    "هاتش_جوبيتير_بويلدير_بلوجين_جوبيتير_بويلد_هوك": "hatch_jupyter_builder.plugin.JupyterBuildHook",
    "هاتش_جوبيتير_بويلدير_بلوجين_جوبيتير_بويلد_هوك_ينيتياليز": "hatch_jupyter_builder.plugin.JupyterBuildHook.initialize",
    "هاتش_جوبيتير_بويلدير_كلي_شغّل": "hatch_jupyter_builder.cli.run",
    "هاتش_جوبيتير_بويلدير_كلي_ماك_بارسير": "hatch_jupyter_builder.cli.make_parser",
    "هاتش_جوبيتير_بويلدير_كومبار_ميجراتيد_كلي_بويلد_ملف": "hatch_jupyter_builder.compare_migrated.cli.build_file",
    "هاتش_جوبيتير_بويلدير_كومبار_ميجراتيد_كلي_جلب_اضمم_ناميس": "hatch_jupyter_builder.compare_migrated.cli.get_zip_names",
    "هاتش_جوبيتير_بويلدير_كومبار_ميجراتيد_كلي_جلب_تار_ناميس": "hatch_jupyter_builder.compare_migrated.cli.get_tar_names",
    "هاتش_جوبيتير_بويلدير_كومبار_ميجراتيد_كلي_شغّل": "hatch_jupyter_builder.compare_migrated.cli.run",
    "هاتش_جوبيتير_بويلدير_كومبار_ميجراتيد_كلي_صفّي_ملف": "hatch_jupyter_builder.compare_migrated.cli.filter_file",
    "هاتش_جوبيتير_بويلدير_كومبار_ميجراتيد_كلي_ماك_بارسير": "hatch_jupyter_builder.compare_migrated.cli.make_parser",
    "هاتش_جوبيتير_بويلدير_كومبار_ميجراتيد_كلي_مين": "hatch_jupyter_builder.compare_migrated.cli.main",
    "هاتش_جوبيتير_بويلدير_ميجرات_كلي_شغّل": "hatch_jupyter_builder.migrate.cli.run",
    "هاتش_جوبيتير_بويلدير_ميجرات_كلي_ماك_بارسير": "hatch_jupyter_builder.migrate.cli.make_parser",
    "هاتش_جوبيتير_بويلدير_ميجرات_كلي_مين": "hatch_jupyter_builder.migrate.cli.main",
    "هاتش_جوبيتير_بويلدير_هوكس_هاتش_ريجيستير_بويلد_هوك": "hatch_jupyter_builder.hooks.hatch_register_build_hook",
    "هاتش_جوبيتير_بويلدير_وتيلس_جلب_بويلد_فونك": "hatch_jupyter_builder.utils.get_build_func",
    "هاتش_جوبيتير_بويلدير_وتيلس_ريكورسيف_متيم": "hatch_jupyter_builder.utils.recursive_mtime",
    "هاتش_جوبيتير_بويلدير_وتيلس_شاولد_سكيب": "hatch_jupyter_builder.utils.should_skip",
    "هاتش_جوبيتير_بويلدير_وتيلس_شغّل": "hatch_jupyter_builder.utils.run",
    "هاتش_جوبيتير_بويلدير_وتيلس_قائمة_2_كمدلين": "hatch_jupyter_builder.utils.list2cmdline",
    "هاتش_جوبيتير_بويلدير_وتيلس_كومبار_ريكورسيف_متيم": "hatch_jupyter_builder.utils.compare_recursive_mtime",
    "هاتش_جوبيتير_بويلدير_وتيلس_متيم": "hatch_jupyter_builder.utils.mtime",
    "هاتش_جوبيتير_بويلدير_وتيلس_نبم_بويلدير": "hatch_jupyter_builder.utils.npm_builder",
    "هاتش_جوبيتير_بويلدير_وتيلس_نورماليز_كمد": "hatch_jupyter_builder.utils.normalize_cmd",
    "هاتش_جوبيتير_بويلدير_وتيلس_نورماليز_كوارجس": "hatch_jupyter_builder.utils.normalize_kwargs",
    "هاتش_جوبيتير_بويلدير_وتيلس_هل_ستال": "hatch_jupyter_builder.utils.is_stale",
    "هاتش_جوبيتير_بويلدير_وتيلس_ينستال_بر_كوميت_هوك": "hatch_jupyter_builder.utils.install_pre_commit_hook",
    "هاتش_جوبيتير_بويلدير_وتيلس_ينسور_تارجيتس": "hatch_jupyter_builder.utils.ensure_targets",
}

HATCH_JUPYTER_BUILDER_CONSTS = {
    "هاتش_جوبيتير_بويلدير_بلوجين_جوبيتير_بويلد_هوك_بلوجين_NAME": "hatch_jupyter_builder.plugin.JupyterBuildHook.PLUGIN_NAME",
}

IMPORT_MODULES = ['hatch_jupyter_builder', 'hatch_jupyter_builder.cli', 'hatch_jupyter_builder.compare_migrated.cli', 'hatch_jupyter_builder.hooks', 'hatch_jupyter_builder.migrate.cli', 'hatch_jupyter_builder.plugin', 'hatch_jupyter_builder.utils']
IMPORT_CHECK = r"(?<![\w.])(?:hatch_jupyter_builder)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

HATCH_JUPYTER_BUILDER_HELP = [
    "# hatch_jupyter_builder - مكتبة hatch_jupyter_builder للغة APL",
]

_HATCH_JUPYTER_BUILDER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _hatch_jupyter_builder_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in HATCH_JUPYTER_BUILDER_CONSTS:
        return HATCH_JUPYTER_BUILDER_CONSTS[word]
    if word in HATCH_JUPYTER_BUILDER_FUNCS:
        return HATCH_JUPYTER_BUILDER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def HATCH_JUPYTER_BUILDER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _HATCH_JUPYTER_BUILDER_TOKEN.sub(_hatch_jupyter_builder_replace, text)
