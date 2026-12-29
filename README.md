Last updated: 2026-12-10

# مكتبة pathable للغة APL

مكتبة pathable للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pathable`.

## التثبيت

```
عمار مكتبة تحميل pathable
```

أو من داخل مشروعك:

```apl
استورد pathable
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pathable`، فلازم تكون متسطبة:

```
pip install pathable
```

## الكلمات اللي بتضيفها

**59 عنصراً عربياً** (الدوال: 57، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `باثابل_اكسيسورس_سوبسكريبتابل_اكسيسور` | `pathable.accessors.SubscriptableAccessor` | دالة |
| `باثابل_اكسيسورس_لوكوب_اكسيسور` | `pathable.accessors.LookupAccessor` | دالة |
| `باثابل_اكسيسورس_لوكوب_اكسيسور_حالة` | `pathable.accessors.LookupAccessor.stat` | دالة |
| `باثابل_اكسيسورس_لوكوب_اكسيسور_ريكوير_تشيلد` | `pathable.accessors.LookupAccessor.require_child` | دالة |
| `باثابل_اكسيسورس_لوكوب_اكسيسور_طول` | `pathable.accessors.LookupAccessor.len` | دالة |
| `باثابل_اكسيسورس_لوكوب_اكسيسور_مفاتيح` | `pathable.accessors.LookupAccessor.keys` | دالة |
| `باثابل_اكسيسورس_لوكوب_اكسيسور_يحتوي` | `pathable.accessors.LookupAccessor.contains` | دالة |
| `باثابل_اكسيسورس_مخزّن_سوبسكريبتابل_اكسيسور` | `pathable.accessors.CachedSubscriptableAccessor` | دالة |
| `باثابل_اكسيسورس_مخزّن_سوبسكريبتابل_اكسيسور_اقرأ` | `pathable.accessors.CachedSubscriptableAccessor.read` | دالة |
| `باثابل_اكسيسورس_مخزّن_سوبسكريبتابل_اكسيسور_امسح_ذاكرة_مؤقتة` | `pathable.accessors.CachedSubscriptableAccessor.clear_cache` | دالة |
| `باثابل_اكسيسورس_مخزّن_سوبسكريبتابل_اكسيسور_ديسابل_ذاكرة_مؤقتة` | `pathable.accessors.CachedSubscriptableAccessor.disable_cache` | دالة |
| `باثابل_اكسيسورس_مخزّن_سوبسكريبتابل_اكسيسور_ينابل_ذاكرة_مؤقتة` | `pathable.accessors.CachedSubscriptableAccessor.enable_cache` | دالة |
| `باثابل_اكسيسورس_مسار_اكسيسور` | `pathable.accessors.PathAccessor` | دالة |
| `باثابل_اكسيسورس_مسار_اكسيسور_اقرأ` | `pathable.accessors.PathAccessor.read` | دالة |
| `باثابل_اكسيسورس_مسار_اكسيسور_حالة` | `pathable.accessors.PathAccessor.stat` | دالة |
| `باثابل_اكسيسورس_مسار_اكسيسور_ريكوير_تشيلد` | `pathable.accessors.PathAccessor.require_child` | دالة |
| `باثابل_اكسيسورس_مسار_اكسيسور_طول` | `pathable.accessors.PathAccessor.len` | دالة |
| `باثابل_اكسيسورس_مسار_اكسيسور_مفاتيح` | `pathable.accessors.PathAccessor.keys` | دالة |
| `باثابل_اكسيسورس_مسار_اكسيسور_يحتوي` | `pathable.accessors.PathAccessor.contains` | دالة |
| `باثابل_اكسيسورس_نود_اكسيسور` | `pathable.accessors.NodeAccessor` | دالة |
| `باثابل_اكسيسورس_نود_اكسيسور_اقرأ` | `pathable.accessors.NodeAccessor.read` | دالة |
| `باثابل_اكسيسورس_نود_اكسيسور_حالة` | `pathable.accessors.NodeAccessor.stat` | دالة |
| `باثابل_اكسيسورس_نود_اكسيسور_ريكوير_تشيلد` | `pathable.accessors.NodeAccessor.require_child` | دالة |
| `باثابل_اكسيسورس_نود_اكسيسور_طول` | `pathable.accessors.NodeAccessor.len` | دالة |
| `باثابل_اكسيسورس_نود_اكسيسور_فاليدات` | `pathable.accessors.NodeAccessor.validate` | دالة |
| `باثابل_اكسيسورس_نود_اكسيسور_مفاتيح` | `pathable.accessors.NodeAccessor.keys` | دالة |
| `باثابل_اكسيسورس_نود_اكسيسور_هل_ترافيرسابل` | `pathable.accessors.NodeAccessor.is_traversable` | دالة |
| `باثابل_اكسيسورس_نود_اكسيسور_يحتوي` | `pathable.accessors.NodeAccessor.contains` | دالة |
| `باثابل_باثس_أساس_مسار` | `pathable.paths.BasePath` | دالة |
| `باثابل_باثس_أساس_مسار_اس_بوسيكس` | `pathable.paths.BasePath.as_posix` | دالة |
| `باثابل_باثس_أساس_مسار_اسم` | `pathable.paths.BasePath.name` | دالة |
| `باثابل_باثس_أساس_مسار_بارينت` | `pathable.paths.BasePath.parent` | دالة |
| `باثابل_باثس_أساس_مسار_بارينتس` | `pathable.paths.BasePath.parents` | دالة |
| `باثابل_باثس_أساس_مسار_جوينباث` | `pathable.paths.BasePath.joinpath` | دالة |
| `باثابل_باثس_أساس_مسار_ريلاتيف_إلى` | `pathable.paths.BasePath.relative_to` | دالة |
| `باثابل_باثس_أساس_مسار_ستيم` | `pathable.paths.BasePath.stem` | دالة |
| `باثابل_باثس_أساس_مسار_سوفيكس` | `pathable.paths.BasePath.suffix` | دالة |
| `باثابل_باثس_أساس_مسار_سوفيكسيس` | `pathable.paths.BasePath.suffixes` | دالة |
| `باثابل_باثس_أساس_مسار_هل_ريلاتيف_إلى` | `pathable.paths.BasePath.is_relative_to` | دالة |
| `باثابل_باثس_أساس_مسار_ويث_اسم` | `pathable.paths.BasePath.with_name` | دالة |
| `باثابل_باثس_أساس_مسار_ويث_سوفيكس` | `pathable.paths.BasePath.with_suffix` | دالة |
| `باثابل_باثس_اكسيسور_مسار` | `pathable.paths.AccessorPath` | دالة |
| `باثابل_باثس_اكسيسور_مسار_افتح` | `pathable.paths.AccessorPath.open` | دالة |
| `باثابل_باثس_اكسيسور_مسار_اقرأ_قيمة` | `pathable.paths.AccessorPath.read_value` | دالة |
| `باثابل_باثس_اكسيسور_مسار_جلب` | `pathable.paths.AccessorPath.get` | دالة |
| `باثابل_باثس_اكسيسور_مسار_حالة` | `pathable.paths.AccessorPath.stat` | دالة |
| `باثابل_باثس_اكسيسور_مسار_عناصر` | `pathable.paths.AccessorPath.items` | دالة |
| `باثابل_باثس_اكسيسور_مسار_مفاتيح` | `pathable.paths.AccessorPath.keys` | دالة |
| `باثابل_باثس_اكسيسور_مسار_هل_ترافيرسابل` | `pathable.paths.AccessorPath.is_traversable` | دالة |
| `باثابل_باثس_اكسيسور_مسار_هل_سام_بيندينج` | `pathable.paths.AccessorPath.is_same_binding` | دالة |
| `باثابل_باثس_اكسيسور_مسار_يكسيستس` | `pathable.paths.AccessorPath.exists` | دالة |
| `باثابل_باثس_فيليسيستيم_مسار` | `pathable.paths.FilesystemPath` | دالة |
| `باثابل_باثس_فيليسيستيم_مسار_فروم_مسار` | `pathable.paths.FilesystemPath.from_path` | دالة |
| `باثابل_باثس_لوكوب_مسار` | `pathable.paths.LookupPath` | دالة |
| `باثابل_باثس_لوكوب_مسار_فروم_لوكوب` | `pathable.paths.LookupPath.from_lookup` | دالة |
| `باثابل_بارسيرس_بارس_أجزاء` | `pathable.parsers.parse_parts` | دالة |
| `باثابل_بروتوكولس_سوبسكريبتابل` | `pathable.protocols.Subscriptable` | دالة |
| `باثابل_باثس_سيباراتور` | `pathable.paths.SEPARATOR` | ثابت |
| `باثابل_بارسيرس_سيباراتور` | `pathable.parsers.SEPARATOR` | ثابت |
