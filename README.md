# مكتبة configupdater للغة APL

مكتبة configupdater للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `configupdater`.

## التثبيت

```
عمار مكتبة تحميل configupdater
```

أو من داخل مشروعك:

```apl
استورد configupdater
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `configupdater`، فلازم تكون متسطبة:

```
pip install ConfigUpdater
```

## الكلمات اللي بتضيفها

**80 عنصراً عربياً** (الدوال: 75، الثوابت: 5).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كونفيجوبداتير_بارسير_بارسير` | `configupdater.parser.Parser` | دالة |
| `كونفيجوبداتير_بارسير_بارسير_اقرأ` | `configupdater.parser.Parser.read` | دالة |
| `كونفيجوبداتير_بارسير_بارسير_اقرأ_ملف` | `configupdater.parser.Parser.read_file` | دالة |
| `كونفيجوبداتير_بارسير_بارسير_اقرأ_نص` | `configupdater.parser.Parser.read_string` | دالة |
| `كونفيجوبداتير_بارسير_بارسير_وبتيونكسفورم` | `configupdater.parser.Parser.optionxform` | دالة |
| `كونفيجوبداتير_بارسير_ينكونسيستينت_حالة_خطأ` | `configupdater.parser.InconsistentStateError` | دالة |
| `كونفيجوبداتير_بلوك_اسيجن_مولتيلين_قيمة_خطأ` | `configupdater.block.AssignMultilineValueError` | دالة |
| `كونفيجوبداتير_بلوك_الريدي_اتاتشيد_خطأ` | `configupdater.block.AlreadyAttachedError` | دالة |
| `كونفيجوبداتير_بلوك_بلوك` | `configupdater.block.Block` | دالة |
| `كونفيجوبداتير_بلوك_بلوك_أضف_سطر` | `configupdater.block.Block.add_line` | دالة |
| `كونفيجوبداتير_بلوك_بلوك_اتاتش` | `configupdater.block.Block.attach` | دالة |
| `كونفيجوبداتير_بلوك_بلوك_ديتاتش` | `configupdater.block.Block.detach` | دالة |
| `كونفيجوبداتير_بلوك_بلوك_يملك_كونتينير` | `configupdater.block.Block.has_container` | دالة |
| `كونفيجوبداتير_بلوك_سباك` | `configupdater.block.Space` | دالة |
| `كونفيجوبداتير_بلوك_كومينت` | `configupdater.block.Comment` | دالة |
| `كونفيجوبداتير_بلوك_نوت_اتاتشيد_خطأ` | `configupdater.block.NotAttachedError` | دالة |
| `كونفيجوبداتير_بويلدير_بلوك_بويلدير` | `configupdater.builder.BlockBuilder` | دالة |
| `كونفيجوبداتير_بويلدير_بلوك_بويلدير_خيار` | `configupdater.builder.BlockBuilder.option` | دالة |
| `كونفيجوبداتير_بويلدير_بلوك_بويلدير_سباك` | `configupdater.builder.BlockBuilder.space` | دالة |
| `كونفيجوبداتير_بويلدير_بلوك_بويلدير_سيكتيون` | `configupdater.builder.BlockBuilder.section` | دالة |
| `كونفيجوبداتير_بويلدير_بلوك_بويلدير_كومينت` | `configupdater.builder.BlockBuilder.comment` | دالة |
| `كونفيجوبداتير_خيار_خيار` | `configupdater.option.Option` | دالة |
| `كونفيجوبداتير_خيار_خيار_أضف_سطر` | `configupdater.option.Option.add_line` | دالة |
| `كونفيجوبداتير_خيار_خيار_أضف_قيمة` | `configupdater.option.Option.add_value` | دالة |
| `كونفيجوبداتير_خيار_خيار_ألحق` | `configupdater.option.Option.append` | دالة |
| `كونفيجوبداتير_خيار_خيار_اس_قائمة` | `configupdater.option.Option.as_list` | دالة |
| `كونفيجوبداتير_خيار_خيار_ضبط_قيم` | `configupdater.option.Option.set_values` | دالة |
| `كونفيجوبداتير_خيار_خيار_قيمة_بدء_يدكس` | `configupdater.option.Option.value_start_idx` | دالة |
| `كونفيجوبداتير_خيار_لاشيء_قيمة_ديسالويد` | `configupdater.option.NoneValueDisallowed` | دالة |
| `كونفيجوبداتير_خيار_لاشيء_قيمة_ديسالويد_وارن` | `configupdater.option.NoneValueDisallowed.warn` | دالة |
| `كونفيجوبداتير_خيار_هل_مولتي_سطر` | `configupdater.option.is_multi_line` | دالة |
| `كونفيجوبداتير_دوكومينت_دوكومينت` | `configupdater.document.Document` | دالة |
| `كونفيجوبداتير_دوكومينت_دوكومينت_أضف_سيكتيون` | `configupdater.document.Document.add_section` | دالة |
| `كونفيجوبداتير_دوكومينت_دوكومينت_إلى_قاموس` | `configupdater.document.Document.to_dict` | دالة |
| `كونفيجوبداتير_دوكومينت_دوكومينت_احذف_خيار` | `configupdater.document.Document.remove_option` | دالة |
| `كونفيجوبداتير_دوكومينت_دوكومينت_احذف_سيكتيون` | `configupdater.document.Document.remove_section` | دالة |
| `كونفيجوبداتير_دوكومينت_دوكومينت_امسح` | `configupdater.document.Document.clear` | دالة |
| `كونفيجوبداتير_دوكومينت_دوكومينت_تكرار_سيكتيونس` | `configupdater.document.Document.iter_sections` | دالة |
| `كونفيجوبداتير_دوكومينت_دوكومينت_جلب` | `configupdater.document.Document.get` | دالة |
| `كونفيجوبداتير_دوكومينت_دوكومينت_جلب_سيكتيون` | `configupdater.document.Document.get_section` | دالة |
| `كونفيجوبداتير_دوكومينت_دوكومينت_خيارات` | `configupdater.document.Document.options` | دالة |
| `كونفيجوبداتير_دوكومينت_دوكومينت_سيكتيون_بلوكس` | `configupdater.document.Document.section_blocks` | دالة |
| `كونفيجوبداتير_دوكومينت_دوكومينت_سيكتيونس` | `configupdater.document.Document.sections` | دالة |
| `كونفيجوبداتير_دوكومينت_دوكومينت_ضبط` | `configupdater.document.Document.set` | دالة |
| `كونفيجوبداتير_دوكومينت_دوكومينت_عناصر` | `configupdater.document.Document.items` | دالة |
| `كونفيجوبداتير_دوكومينت_دوكومينت_فاليدات_فورمات` | `configupdater.document.Document.validate_format` | دالة |
| `كونفيجوبداتير_دوكومينت_دوكومينت_وبتيونكسفورم` | `configupdater.document.Document.optionxform` | دالة |
| `كونفيجوبداتير_دوكومينت_دوكومينت_يملك_خيار` | `configupdater.document.Document.has_option` | دالة |
| `كونفيجوبداتير_دوكومينت_دوكومينت_يملك_سيكتيون` | `configupdater.document.Document.has_section` | دالة |
| `كونفيجوبداتير_سيكتيون_سيكتيون` | `configupdater.section.Section` | دالة |
| `كونفيجوبداتير_سيكتيون_سيكتيون_أدرج_عند` | `configupdater.section.Section.insert_at` | دالة |
| `كونفيجوبداتير_سيكتيون_سيكتيون_أضف_خيار` | `configupdater.section.Section.add_option` | دالة |
| `كونفيجوبداتير_سيكتيون_سيكتيون_أضف_سباك` | `configupdater.section.Section.add_space` | دالة |
| `كونفيجوبداتير_سيكتيون_سيكتيون_أضف_كومينت` | `configupdater.section.Section.add_comment` | دالة |
| `كونفيجوبداتير_سيكتيون_سيكتيون_إلى_قاموس` | `configupdater.section.Section.to_dict` | دالة |
| `كونفيجوبداتير_سيكتيون_سيكتيون_إنشاء_خيار` | `configupdater.section.Section.create_option` | دالة |
| `كونفيجوبداتير_سيكتيون_سيكتيون_امسح` | `configupdater.section.Section.clear` | دالة |
| `كونفيجوبداتير_سيكتيون_سيكتيون_تكرار_خيارات` | `configupdater.section.Section.iter_options` | دالة |
| `كونفيجوبداتير_سيكتيون_سيكتيون_جلب` | `configupdater.section.Section.get` | دالة |
| `كونفيجوبداتير_سيكتيون_سيكتيون_خيار_بلوكس` | `configupdater.section.Section.option_blocks` | دالة |
| `كونفيجوبداتير_سيكتيون_سيكتيون_خيارات` | `configupdater.section.Section.options` | دالة |
| `كونفيجوبداتير_سيكتيون_سيكتيون_ضبط` | `configupdater.section.Section.set` | دالة |
| `كونفيجوبداتير_سيكتيون_سيكتيون_عناصر` | `configupdater.section.Section.items` | دالة |
| `كونفيجوبداتير_سيكتيون_سيكتيون_يملك_خيار` | `configupdater.section.Section.has_option` | دالة |
| `كونفيجوبداتير_كونتينير_كونتينير` | `configupdater.container.Container` | دالة |
| `كونفيجوبداتير_كونتينير_كونتينير_ألحق` | `configupdater.container.Container.append` | دالة |
| `كونفيجوبداتير_كونتينير_كونتينير_تكرار_بلوكس` | `configupdater.container.Container.iter_blocks` | دالة |
| `كونفيجوبداتير_كونفيجوبداتير_إعداد_وبداتير` | `configupdater.configupdater.ConfigUpdater` | دالة |
| `كونفيجوبداتير_كونفيجوبداتير_إعداد_وبداتير_اقرأ` | `configupdater.configupdater.ConfigUpdater.read` | دالة |
| `كونفيجوبداتير_كونفيجوبداتير_إعداد_وبداتير_اقرأ_ملف` | `configupdater.configupdater.ConfigUpdater.read_file` | دالة |
| `كونفيجوبداتير_كونفيجوبداتير_إعداد_وبداتير_اقرأ_نص` | `configupdater.configupdater.ConfigUpdater.read_string` | دالة |
| `كونفيجوبداتير_كونفيجوبداتير_إعداد_وبداتير_اكتب` | `configupdater.configupdater.ConfigUpdater.write` | دالة |
| `كونفيجوبداتير_كونفيجوبداتير_إعداد_وبداتير_حدّث_ملف` | `configupdater.configupdater.ConfigUpdater.update_file` | دالة |
| `كونفيجوبداتير_كونفيجوبداتير_إعداد_وبداتير_فاليدات_فورمات` | `configupdater.configupdater.ConfigUpdater.validate_format` | دالة |
| `كونفيجوبداتير_كونفيجوبداتير_نو_إعداد_ملف_اقرأ_خطأ` | `configupdater.configupdater.NoConfigFileReadError` | دالة |
| `كونفيجوبداتير_بلوك_TYPE_تشيكينج` | `configupdater.block.TYPE_CHECKING` | ثابت |
| `كونفيجوبداتير_بويلدير_TYPE_تشيكينج` | `configupdater.builder.TYPE_CHECKING` | ثابت |
| `كونفيجوبداتير_خيار_TYPE_تشيكينج` | `configupdater.option.TYPE_CHECKING` | ثابت |
| `كونفيجوبداتير_سيكتيون_TYPE_تشيكينج` | `configupdater.section.TYPE_CHECKING` | ثابت |
| `كونفيجوبداتير_كونتينير_TYPE_تشيكينج` | `configupdater.container.TYPE_CHECKING` | ثابت |
