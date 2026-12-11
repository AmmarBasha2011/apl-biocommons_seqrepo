# مكتبة biocommons_seqrepo للغة APL

مكتبة biocommons للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `biocommons`.

## التثبيت

```
عمار مكتبة تحميل biocommons_seqrepo
```

أو من داخل مشروعك:

```apl
استورد biocommons
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `biocommons`، فلازم تكون متسطبة:

```
pip install biocommons.seqrepo
```

## الكلمات اللي بتضيفها

**65 عنصراً عربياً** (الدوال: 57، الثوابت: 8).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيوكومونس_سيقريبو_إعداد_بارس_كاتشينج_ينف_فار` | `biocommons.seqrepo.config.parse_caching_env_var` | دالة |
| `بيوكومونس_سيقريبو_داتابروكسي_إنشاء_داتابروكسي` | `biocommons.seqrepo.dataproxy.create_dataproxy` | دالة |
| `بيوكومونس_سيقريبو_داتابروكسي_تسلسل_ريبو_REST_بيانات_بروكسي` | `biocommons.seqrepo.dataproxy.SeqRepoRESTDataProxy` | دالة |
| `بيوكومونس_سيقريبو_داتابروكسي_تسلسل_ريبو_بيانات_بروكسي` | `biocommons.seqrepo.dataproxy.SeqRepoDataProxy` | دالة |
| `بيوكومونس_سيقريبو_سيقالياسدب_سيقالياسدب_تسلسل_الياس_DB` | `biocommons.seqrepo.seqaliasdb.seqaliasdb.SeqAliasDB` | دالة |
| `بيوكومونس_سيقريبو_سيقالياسدب_سيقالياسدب_تسلسل_الياس_DB_إحصاءات` | `biocommons.seqrepo.seqaliasdb.seqaliasdb.SeqAliasDB.stats` | دالة |
| `بيوكومونس_سيقريبو_سيقالياسدب_سيقالياسدب_تسلسل_الياس_DB_جد_الياسيس` | `biocommons.seqrepo.seqaliasdb.seqaliasdb.SeqAliasDB.find_aliases` | دالة |
| `بيوكومونس_سيقريبو_سيقالياسدب_سيقالياسدب_تسلسل_الياس_DB_ستشيما_فيرسيون` | `biocommons.seqrepo.seqaliasdb.seqaliasdb.SeqAliasDB.schema_version` | دالة |
| `بيوكومونس_سيقريبو_سيقالياسدب_سيقالياسدب_تسلسل_الياس_DB_ستور_الياس` | `biocommons.seqrepo.seqaliasdb.seqaliasdb.SeqAliasDB.store_alias` | دالة |
| `بيوكومونس_سيقريبو_سيقالياسدب_سيقالياسدب_تسلسل_الياس_DB_فيتش_الياسيس` | `biocommons.seqrepo.seqaliasdb.seqaliasdb.SeqAliasDB.fetch_aliases` | دالة |
| `بيوكومونس_سيقريبو_سيقالياسدب_سيقالياسدب_تسلسل_الياس_DB_كوميت` | `biocommons.seqrepo.seqaliasdb.seqaliasdb.SeqAliasDB.commit` | دالة |
| `بيوكومونس_سيقريبو_سيقريبو_تسلسل_بروكسي` | `biocommons.seqrepo.seqrepo.SequenceProxy` | دالة |
| `بيوكومونس_سيقريبو_سيقريبو_تسلسل_ريبو` | `biocommons.seqrepo.seqrepo.SeqRepo` | دالة |
| `بيوكومونس_سيقريبو_سيقريبو_تسلسل_ريبو_ترانسلات_الياس` | `biocommons.seqrepo.seqrepo.SeqRepo.translate_alias` | دالة |
| `بيوكومونس_سيقريبو_سيقريبو_تسلسل_ريبو_ترانسلات_يدينتيفير` | `biocommons.seqrepo.seqrepo.SeqRepo.translate_identifier` | دالة |
| `بيوكومونس_سيقريبو_سيقريبو_تسلسل_ريبو_ستور` | `biocommons.seqrepo.seqrepo.SeqRepo.store` | دالة |
| `بيوكومونس_سيقريبو_سيقريبو_تسلسل_ريبو_فيتش` | `biocommons.seqrepo.seqrepo.SeqRepo.fetch` | دالة |
| `بيوكومونس_سيقريبو_سيقريبو_تسلسل_ريبو_فيتش_وري` | `biocommons.seqrepo.seqrepo.SeqRepo.fetch_uri` | دالة |
| `بيوكومونس_سيقريبو_سيقريبو_تسلسل_ريبو_كوميت` | `biocommons.seqrepo.seqrepo.SeqRepo.commit` | دالة |
| `بيوكومونس_سيقريبو_فاستادير_باسيس_أساس_ريدير` | `biocommons.seqrepo.fastadir.bases.BaseReader` | دالة |
| `بيوكومونس_سيقريبو_فاستادير_باسيس_أساس_ريدير_فيتش` | `biocommons.seqrepo.fastadir.bases.BaseReader.fetch` | دالة |
| `بيوكومونس_سيقريبو_فاستادير_باسيس_أساس_وريتير` | `biocommons.seqrepo.fastadir.bases.BaseWriter` | دالة |
| `بيوكومونس_سيقريبو_فاستادير_باسيس_أساس_وريتير_ستور` | `biocommons.seqrepo.fastadir.bases.BaseWriter.store` | دالة |
| `بيوكومونس_سيقريبو_فاستادير_فابجز_فابجز_ريدير` | `biocommons.seqrepo.fastadir.fabgz.FabgzReader` | دالة |
| `بيوكومونس_سيقريبو_فاستادير_فابجز_فابجز_ريدير_فيتش` | `biocommons.seqrepo.fastadir.fabgz.FabgzReader.fetch` | دالة |
| `بيوكومونس_سيقريبو_فاستادير_فابجز_فابجز_ريدير_مفاتيح` | `biocommons.seqrepo.fastadir.fabgz.FabgzReader.keys` | دالة |
| `بيوكومونس_سيقريبو_فاستادير_فابجز_فابجز_وريتير` | `biocommons.seqrepo.fastadir.fabgz.FabgzWriter` | دالة |
| `بيوكومونس_سيقريبو_فاستادير_فابجز_فابجز_وريتير_أغلق` | `biocommons.seqrepo.fastadir.fabgz.FabgzWriter.close` | دالة |
| `بيوكومونس_سيقريبو_فاستادير_فابجز_فابجز_وريتير_ستور` | `biocommons.seqrepo.fastadir.fabgz.FabgzWriter.store` | دالة |
| `بيوكومونس_سيقريبو_فاستادير_فاستادير_فاستا_دير` | `biocommons.seqrepo.fastadir.fastadir.FastaDir` | دالة |
| `بيوكومونس_سيقريبو_فاستادير_فاستادير_فاستا_دير_إحصاءات` | `biocommons.seqrepo.fastadir.fastadir.FastaDir.stats` | دالة |
| `بيوكومونس_سيقريبو_فاستادير_فاستادير_فاستا_دير_ستشيما_فيرسيون` | `biocommons.seqrepo.fastadir.fastadir.FastaDir.schema_version` | دالة |
| `بيوكومونس_سيقريبو_فاستادير_فاستادير_فاستا_دير_ستور` | `biocommons.seqrepo.fastadir.fastadir.FastaDir.store` | دالة |
| `بيوكومونس_سيقريبو_فاستادير_فاستادير_فاستا_دير_فيتش` | `biocommons.seqrepo.fastadir.fastadir.FastaDir.fetch` | دالة |
| `بيوكومونس_سيقريبو_فاستادير_فاستادير_فاستا_دير_فيتش_سيقينفو` | `biocommons.seqrepo.fastadir.fastadir.FastaDir.fetch_seqinfo` | دالة |
| `بيوكومونس_سيقريبو_فاستادير_فاستادير_فاستا_دير_كوميت` | `biocommons.seqrepo.fastadir.fastadir.FastaDir.commit` | دالة |
| `بيوكومونس_سيقريبو_فاستيتير_فاستيتير_فاستا_تكرار` | `biocommons.seqrepo.fastaiter.fastaiter.FastaIter` | دالة |
| `بيوكومونس_سيقريبو_كلي_أضف_اسيمبلي_ناميس` | `biocommons.seqrepo.cli.add_assembly_names` | دالة |
| `بيوكومونس_سيقريبو_كلي_بارس_ارجومينتس` | `biocommons.seqrepo.cli.parse_arguments` | دالة |
| `بيوكومونس_سيقريبو_كلي_بدء_شيل` | `biocommons.seqrepo.cli.start_shell` | دالة |
| `بيوكومونس_سيقريبو_كلي_بول` | `biocommons.seqrepo.cli.pull` | دالة |
| `بيوكومونس_سيقريبو_كلي_حدّث_ديجيستس` | `biocommons.seqrepo.cli.update_digests` | دالة |
| `بيوكومونس_سيقريبو_كلي_حدّث_لاتيست` | `biocommons.seqrepo.cli.update_latest` | دالة |
| `بيوكومونس_سيقريبو_كلي_حمّل` | `biocommons.seqrepo.cli.load` | دالة |
| `بيوكومونس_سيقريبو_كلي_رسينك_يكس_خطأ` | `biocommons.seqrepo.cli.RsyncExeError` | دالة |
| `بيوكومونس_سيقريبو_كلي_سنابشوت` | `biocommons.seqrepo.cli.snapshot` | دالة |
| `بيوكومونس_سيقريبو_كلي_شو_ستاتوس` | `biocommons.seqrepo.cli.show_status` | دالة |
| `بيوكومونس_سيقريبو_كلي_فيتش_حمّل` | `biocommons.seqrepo.cli.fetch_load` | دالة |
| `بيوكومونس_سيقريبو_كلي_قائمة_ريموت_ينستانسيس` | `biocommons.seqrepo.cli.list_remote_instances` | دالة |
| `بيوكومونس_سيقريبو_كلي_قائمة_لوكال_ينستانسيس` | `biocommons.seqrepo.cli.list_local_instances` | دالة |
| `بيوكومونس_سيقريبو_كلي_مين` | `biocommons.seqrepo.cli.main` | دالة |
| `بيوكومونس_سيقريبو_كلي_وبجراد` | `biocommons.seqrepo.cli.upgrade` | دالة |
| `بيوكومونس_سيقريبو_كلي_يكسبورت` | `biocommons.seqrepo.cli.export` | دالة |
| `بيوكومونس_سيقريبو_كلي_يكسبورت_الياسيس` | `biocommons.seqrepo.cli.export_aliases` | دالة |
| `بيوكومونس_سيقريبو_كلي_ينيت` | `biocommons.seqrepo.cli.init` | دالة |
| `بيوكومونس_سيقريبو_وتيلس_بارس_ديفلين` | `biocommons.seqrepo.utils.parse_defline` | دالة |
| `بيوكومونس_سيقريبو_وتيلس_فاليدات_الياسيس` | `biocommons.seqrepo.utils.validate_aliases` | دالة |
| `بيوكومونس_سيقريبو_إعداد_سيقريبو_FD_CACHE_أقصى_حجم` | `biocommons.seqrepo.config.SEQREPO_FD_CACHE_MAXSIZE` | ثابت |
| `بيوكومونس_سيقريبو_إعداد_سيقريبو_LRU_CACHE_أقصى_حجم` | `biocommons.seqrepo.config.SEQREPO_LRU_CACHE_MAXSIZE` | ثابت |
| `بيوكومونس_سيقريبو_سيقريبو_سيقريبو_FD_CACHE_أقصى_حجم` | `biocommons.seqrepo.seqrepo.SEQREPO_FD_CACHE_MAXSIZE` | ثابت |
| `بيوكومونس_سيقريبو_سيقريبو_سيقريبو_LRU_CACHE_أقصى_حجم` | `biocommons.seqrepo.seqrepo.SEQREPO_LRU_CACHE_MAXSIZE` | ثابت |
| `بيوكومونس_سيقريبو_فاستادير_فاستادير_سيقريبو_LRU_CACHE_أقصى_حجم` | `biocommons.seqrepo.fastadir.fastadir.SEQREPO_LRU_CACHE_MAXSIZE` | ثابت |
| `بيوكومونس_سيقريبو_كلي_افتراضي_ينستانك_NAME_RO` | `biocommons.seqrepo.cli.DEFAULT_INSTANCE_NAME_RO` | ثابت |
| `بيوكومونس_سيقريبو_كلي_افتراضي_ينستانك_NAME_RW` | `biocommons.seqrepo.cli.DEFAULT_INSTANCE_NAME_RW` | ثابت |
| `بيوكومونس_سيقريبو_كلي_سيقريبو_ROOT_DIR` | `biocommons.seqrepo.cli.SEQREPO_ROOT_DIR` | ثابت |
