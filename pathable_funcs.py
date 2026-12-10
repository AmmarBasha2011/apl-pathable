"""مولّد تلقائياً — مكتبة pathable لـ APL.

مكتبة pathable للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pathable، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PATHABLE_FUNCS = {
    "باثابل_اكسيسورس_سوبسكريبتابل_اكسيسور": "pathable.accessors.SubscriptableAccessor",
    "باثابل_اكسيسورس_لوكوب_اكسيسور": "pathable.accessors.LookupAccessor",
    "باثابل_اكسيسورس_لوكوب_اكسيسور_حالة": "pathable.accessors.LookupAccessor.stat",
    "باثابل_اكسيسورس_لوكوب_اكسيسور_ريكوير_تشيلد": "pathable.accessors.LookupAccessor.require_child",
    "باثابل_اكسيسورس_لوكوب_اكسيسور_طول": "pathable.accessors.LookupAccessor.len",
    "باثابل_اكسيسورس_لوكوب_اكسيسور_مفاتيح": "pathable.accessors.LookupAccessor.keys",
    "باثابل_اكسيسورس_لوكوب_اكسيسور_يحتوي": "pathable.accessors.LookupAccessor.contains",
    "باثابل_اكسيسورس_مخزّن_سوبسكريبتابل_اكسيسور": "pathable.accessors.CachedSubscriptableAccessor",
    "باثابل_اكسيسورس_مخزّن_سوبسكريبتابل_اكسيسور_اقرأ": "pathable.accessors.CachedSubscriptableAccessor.read",
    "باثابل_اكسيسورس_مخزّن_سوبسكريبتابل_اكسيسور_امسح_ذاكرة_مؤقتة": "pathable.accessors.CachedSubscriptableAccessor.clear_cache",
    "باثابل_اكسيسورس_مخزّن_سوبسكريبتابل_اكسيسور_ديسابل_ذاكرة_مؤقتة": "pathable.accessors.CachedSubscriptableAccessor.disable_cache",
    "باثابل_اكسيسورس_مخزّن_سوبسكريبتابل_اكسيسور_ينابل_ذاكرة_مؤقتة": "pathable.accessors.CachedSubscriptableAccessor.enable_cache",
    "باثابل_اكسيسورس_مسار_اكسيسور": "pathable.accessors.PathAccessor",
    "باثابل_اكسيسورس_مسار_اكسيسور_اقرأ": "pathable.accessors.PathAccessor.read",
    "باثابل_اكسيسورس_مسار_اكسيسور_حالة": "pathable.accessors.PathAccessor.stat",
    "باثابل_اكسيسورس_مسار_اكسيسور_ريكوير_تشيلد": "pathable.accessors.PathAccessor.require_child",
    "باثابل_اكسيسورس_مسار_اكسيسور_طول": "pathable.accessors.PathAccessor.len",
    "باثابل_اكسيسورس_مسار_اكسيسور_مفاتيح": "pathable.accessors.PathAccessor.keys",
    "باثابل_اكسيسورس_مسار_اكسيسور_يحتوي": "pathable.accessors.PathAccessor.contains",
    "باثابل_اكسيسورس_نود_اكسيسور": "pathable.accessors.NodeAccessor",
    "باثابل_اكسيسورس_نود_اكسيسور_اقرأ": "pathable.accessors.NodeAccessor.read",
    "باثابل_اكسيسورس_نود_اكسيسور_حالة": "pathable.accessors.NodeAccessor.stat",
    "باثابل_اكسيسورس_نود_اكسيسور_ريكوير_تشيلد": "pathable.accessors.NodeAccessor.require_child",
    "باثابل_اكسيسورس_نود_اكسيسور_طول": "pathable.accessors.NodeAccessor.len",
    "باثابل_اكسيسورس_نود_اكسيسور_فاليدات": "pathable.accessors.NodeAccessor.validate",
    "باثابل_اكسيسورس_نود_اكسيسور_مفاتيح": "pathable.accessors.NodeAccessor.keys",
    "باثابل_اكسيسورس_نود_اكسيسور_هل_ترافيرسابل": "pathable.accessors.NodeAccessor.is_traversable",
    "باثابل_اكسيسورس_نود_اكسيسور_يحتوي": "pathable.accessors.NodeAccessor.contains",
    "باثابل_باثس_أساس_مسار": "pathable.paths.BasePath",
    "باثابل_باثس_أساس_مسار_اس_بوسيكس": "pathable.paths.BasePath.as_posix",
    "باثابل_باثس_أساس_مسار_اسم": "pathable.paths.BasePath.name",
    "باثابل_باثس_أساس_مسار_بارينت": "pathable.paths.BasePath.parent",
    "باثابل_باثس_أساس_مسار_بارينتس": "pathable.paths.BasePath.parents",
    "باثابل_باثس_أساس_مسار_جوينباث": "pathable.paths.BasePath.joinpath",
    "باثابل_باثس_أساس_مسار_ريلاتيف_إلى": "pathable.paths.BasePath.relative_to",
    "باثابل_باثس_أساس_مسار_ستيم": "pathable.paths.BasePath.stem",
    "باثابل_باثس_أساس_مسار_سوفيكس": "pathable.paths.BasePath.suffix",
    "باثابل_باثس_أساس_مسار_سوفيكسيس": "pathable.paths.BasePath.suffixes",
    "باثابل_باثس_أساس_مسار_هل_ريلاتيف_إلى": "pathable.paths.BasePath.is_relative_to",
    "باثابل_باثس_أساس_مسار_ويث_اسم": "pathable.paths.BasePath.with_name",
    "باثابل_باثس_أساس_مسار_ويث_سوفيكس": "pathable.paths.BasePath.with_suffix",
    "باثابل_باثس_اكسيسور_مسار": "pathable.paths.AccessorPath",
    "باثابل_باثس_اكسيسور_مسار_افتح": "pathable.paths.AccessorPath.open",
    "باثابل_باثس_اكسيسور_مسار_اقرأ_قيمة": "pathable.paths.AccessorPath.read_value",
    "باثابل_باثس_اكسيسور_مسار_جلب": "pathable.paths.AccessorPath.get",
    "باثابل_باثس_اكسيسور_مسار_حالة": "pathable.paths.AccessorPath.stat",
    "باثابل_باثس_اكسيسور_مسار_عناصر": "pathable.paths.AccessorPath.items",
    "باثابل_باثس_اكسيسور_مسار_مفاتيح": "pathable.paths.AccessorPath.keys",
    "باثابل_باثس_اكسيسور_مسار_هل_ترافيرسابل": "pathable.paths.AccessorPath.is_traversable",
    "باثابل_باثس_اكسيسور_مسار_هل_سام_بيندينج": "pathable.paths.AccessorPath.is_same_binding",
    "باثابل_باثس_اكسيسور_مسار_يكسيستس": "pathable.paths.AccessorPath.exists",
    "باثابل_باثس_فيليسيستيم_مسار": "pathable.paths.FilesystemPath",
    "باثابل_باثس_فيليسيستيم_مسار_فروم_مسار": "pathable.paths.FilesystemPath.from_path",
    "باثابل_باثس_لوكوب_مسار": "pathable.paths.LookupPath",
    "باثابل_باثس_لوكوب_مسار_فروم_لوكوب": "pathable.paths.LookupPath.from_lookup",
    "باثابل_بارسيرس_بارس_أجزاء": "pathable.parsers.parse_parts",
    "باثابل_بروتوكولس_سوبسكريبتابل": "pathable.protocols.Subscriptable",
}

PATHABLE_CONSTS = {
    "باثابل_باثس_سيباراتور": "pathable.paths.SEPARATOR",
    "باثابل_بارسيرس_سيباراتور": "pathable.parsers.SEPARATOR",
}

IMPORT_MODULES = ['pathable', 'pathable.accessors', 'pathable.parsers', 'pathable.paths', 'pathable.protocols']
IMPORT_CHECK = r"(?<![\w.])(?:pathable)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PATHABLE_HELP = [
    "# pathable - مكتبة pathable للغة APL",
]

_PATHABLE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pathable_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PATHABLE_CONSTS:
        return PATHABLE_CONSTS[word]
    if word in PATHABLE_FUNCS:
        return PATHABLE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PATHABLE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PATHABLE_TOKEN.sub(_pathable_replace, text)
