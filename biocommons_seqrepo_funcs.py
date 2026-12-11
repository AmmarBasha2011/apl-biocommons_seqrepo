"""مولّد تلقائياً — مكتبة biocommons_seqrepo لـ APL.

مكتبة biocommons للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية biocommons، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BIOCOMMONS_SEQREPO_FUNCS = {
    "بيوكومونس_سيقريبو_إعداد_بارس_كاتشينج_ينف_فار": "biocommons.seqrepo.config.parse_caching_env_var",
    "بيوكومونس_سيقريبو_داتابروكسي_إنشاء_داتابروكسي": "biocommons.seqrepo.dataproxy.create_dataproxy",
    "بيوكومونس_سيقريبو_داتابروكسي_تسلسل_ريبو_REST_بيانات_بروكسي": "biocommons.seqrepo.dataproxy.SeqRepoRESTDataProxy",
    "بيوكومونس_سيقريبو_داتابروكسي_تسلسل_ريبو_بيانات_بروكسي": "biocommons.seqrepo.dataproxy.SeqRepoDataProxy",
    "بيوكومونس_سيقريبو_سيقالياسدب_سيقالياسدب_تسلسل_الياس_DB": "biocommons.seqrepo.seqaliasdb.seqaliasdb.SeqAliasDB",
    "بيوكومونس_سيقريبو_سيقالياسدب_سيقالياسدب_تسلسل_الياس_DB_إحصاءات": "biocommons.seqrepo.seqaliasdb.seqaliasdb.SeqAliasDB.stats",
    "بيوكومونس_سيقريبو_سيقالياسدب_سيقالياسدب_تسلسل_الياس_DB_جد_الياسيس": "biocommons.seqrepo.seqaliasdb.seqaliasdb.SeqAliasDB.find_aliases",
    "بيوكومونس_سيقريبو_سيقالياسدب_سيقالياسدب_تسلسل_الياس_DB_ستشيما_فيرسيون": "biocommons.seqrepo.seqaliasdb.seqaliasdb.SeqAliasDB.schema_version",
    "بيوكومونس_سيقريبو_سيقالياسدب_سيقالياسدب_تسلسل_الياس_DB_ستور_الياس": "biocommons.seqrepo.seqaliasdb.seqaliasdb.SeqAliasDB.store_alias",
    "بيوكومونس_سيقريبو_سيقالياسدب_سيقالياسدب_تسلسل_الياس_DB_فيتش_الياسيس": "biocommons.seqrepo.seqaliasdb.seqaliasdb.SeqAliasDB.fetch_aliases",
    "بيوكومونس_سيقريبو_سيقالياسدب_سيقالياسدب_تسلسل_الياس_DB_كوميت": "biocommons.seqrepo.seqaliasdb.seqaliasdb.SeqAliasDB.commit",
    "بيوكومونس_سيقريبو_سيقريبو_تسلسل_بروكسي": "biocommons.seqrepo.seqrepo.SequenceProxy",
    "بيوكومونس_سيقريبو_سيقريبو_تسلسل_ريبو": "biocommons.seqrepo.seqrepo.SeqRepo",
    "بيوكومونس_سيقريبو_سيقريبو_تسلسل_ريبو_ترانسلات_الياس": "biocommons.seqrepo.seqrepo.SeqRepo.translate_alias",
    "بيوكومونس_سيقريبو_سيقريبو_تسلسل_ريبو_ترانسلات_يدينتيفير": "biocommons.seqrepo.seqrepo.SeqRepo.translate_identifier",
    "بيوكومونس_سيقريبو_سيقريبو_تسلسل_ريبو_ستور": "biocommons.seqrepo.seqrepo.SeqRepo.store",
    "بيوكومونس_سيقريبو_سيقريبو_تسلسل_ريبو_فيتش": "biocommons.seqrepo.seqrepo.SeqRepo.fetch",
    "بيوكومونس_سيقريبو_سيقريبو_تسلسل_ريبو_فيتش_وري": "biocommons.seqrepo.seqrepo.SeqRepo.fetch_uri",
    "بيوكومونس_سيقريبو_سيقريبو_تسلسل_ريبو_كوميت": "biocommons.seqrepo.seqrepo.SeqRepo.commit",
    "بيوكومونس_سيقريبو_فاستادير_باسيس_أساس_ريدير": "biocommons.seqrepo.fastadir.bases.BaseReader",
    "بيوكومونس_سيقريبو_فاستادير_باسيس_أساس_ريدير_فيتش": "biocommons.seqrepo.fastadir.bases.BaseReader.fetch",
    "بيوكومونس_سيقريبو_فاستادير_باسيس_أساس_وريتير": "biocommons.seqrepo.fastadir.bases.BaseWriter",
    "بيوكومونس_سيقريبو_فاستادير_باسيس_أساس_وريتير_ستور": "biocommons.seqrepo.fastadir.bases.BaseWriter.store",
    "بيوكومونس_سيقريبو_فاستادير_فابجز_فابجز_ريدير": "biocommons.seqrepo.fastadir.fabgz.FabgzReader",
    "بيوكومونس_سيقريبو_فاستادير_فابجز_فابجز_ريدير_فيتش": "biocommons.seqrepo.fastadir.fabgz.FabgzReader.fetch",
    "بيوكومونس_سيقريبو_فاستادير_فابجز_فابجز_ريدير_مفاتيح": "biocommons.seqrepo.fastadir.fabgz.FabgzReader.keys",
    "بيوكومونس_سيقريبو_فاستادير_فابجز_فابجز_وريتير": "biocommons.seqrepo.fastadir.fabgz.FabgzWriter",
    "بيوكومونس_سيقريبو_فاستادير_فابجز_فابجز_وريتير_أغلق": "biocommons.seqrepo.fastadir.fabgz.FabgzWriter.close",
    "بيوكومونس_سيقريبو_فاستادير_فابجز_فابجز_وريتير_ستور": "biocommons.seqrepo.fastadir.fabgz.FabgzWriter.store",
    "بيوكومونس_سيقريبو_فاستادير_فاستادير_فاستا_دير": "biocommons.seqrepo.fastadir.fastadir.FastaDir",
    "بيوكومونس_سيقريبو_فاستادير_فاستادير_فاستا_دير_إحصاءات": "biocommons.seqrepo.fastadir.fastadir.FastaDir.stats",
    "بيوكومونس_سيقريبو_فاستادير_فاستادير_فاستا_دير_ستشيما_فيرسيون": "biocommons.seqrepo.fastadir.fastadir.FastaDir.schema_version",
    "بيوكومونس_سيقريبو_فاستادير_فاستادير_فاستا_دير_ستور": "biocommons.seqrepo.fastadir.fastadir.FastaDir.store",
    "بيوكومونس_سيقريبو_فاستادير_فاستادير_فاستا_دير_فيتش": "biocommons.seqrepo.fastadir.fastadir.FastaDir.fetch",
    "بيوكومونس_سيقريبو_فاستادير_فاستادير_فاستا_دير_فيتش_سيقينفو": "biocommons.seqrepo.fastadir.fastadir.FastaDir.fetch_seqinfo",
    "بيوكومونس_سيقريبو_فاستادير_فاستادير_فاستا_دير_كوميت": "biocommons.seqrepo.fastadir.fastadir.FastaDir.commit",
    "بيوكومونس_سيقريبو_فاستيتير_فاستيتير_فاستا_تكرار": "biocommons.seqrepo.fastaiter.fastaiter.FastaIter",
    "بيوكومونس_سيقريبو_كلي_أضف_اسيمبلي_ناميس": "biocommons.seqrepo.cli.add_assembly_names",
    "بيوكومونس_سيقريبو_كلي_بارس_ارجومينتس": "biocommons.seqrepo.cli.parse_arguments",
    "بيوكومونس_سيقريبو_كلي_بدء_شيل": "biocommons.seqrepo.cli.start_shell",
    "بيوكومونس_سيقريبو_كلي_بول": "biocommons.seqrepo.cli.pull",
    "بيوكومونس_سيقريبو_كلي_حدّث_ديجيستس": "biocommons.seqrepo.cli.update_digests",
    "بيوكومونس_سيقريبو_كلي_حدّث_لاتيست": "biocommons.seqrepo.cli.update_latest",
    "بيوكومونس_سيقريبو_كلي_حمّل": "biocommons.seqrepo.cli.load",
    "بيوكومونس_سيقريبو_كلي_رسينك_يكس_خطأ": "biocommons.seqrepo.cli.RsyncExeError",
    "بيوكومونس_سيقريبو_كلي_سنابشوت": "biocommons.seqrepo.cli.snapshot",
    "بيوكومونس_سيقريبو_كلي_شو_ستاتوس": "biocommons.seqrepo.cli.show_status",
    "بيوكومونس_سيقريبو_كلي_فيتش_حمّل": "biocommons.seqrepo.cli.fetch_load",
    "بيوكومونس_سيقريبو_كلي_قائمة_ريموت_ينستانسيس": "biocommons.seqrepo.cli.list_remote_instances",
    "بيوكومونس_سيقريبو_كلي_قائمة_لوكال_ينستانسيس": "biocommons.seqrepo.cli.list_local_instances",
    "بيوكومونس_سيقريبو_كلي_مين": "biocommons.seqrepo.cli.main",
    "بيوكومونس_سيقريبو_كلي_وبجراد": "biocommons.seqrepo.cli.upgrade",
    "بيوكومونس_سيقريبو_كلي_يكسبورت": "biocommons.seqrepo.cli.export",
    "بيوكومونس_سيقريبو_كلي_يكسبورت_الياسيس": "biocommons.seqrepo.cli.export_aliases",
    "بيوكومونس_سيقريبو_كلي_ينيت": "biocommons.seqrepo.cli.init",
    "بيوكومونس_سيقريبو_وتيلس_بارس_ديفلين": "biocommons.seqrepo.utils.parse_defline",
    "بيوكومونس_سيقريبو_وتيلس_فاليدات_الياسيس": "biocommons.seqrepo.utils.validate_aliases",
}

BIOCOMMONS_SEQREPO_CONSTS = {
    "بيوكومونس_سيقريبو_إعداد_سيقريبو_FD_CACHE_أقصى_حجم": "biocommons.seqrepo.config.SEQREPO_FD_CACHE_MAXSIZE",
    "بيوكومونس_سيقريبو_إعداد_سيقريبو_LRU_CACHE_أقصى_حجم": "biocommons.seqrepo.config.SEQREPO_LRU_CACHE_MAXSIZE",
    "بيوكومونس_سيقريبو_سيقريبو_سيقريبو_FD_CACHE_أقصى_حجم": "biocommons.seqrepo.seqrepo.SEQREPO_FD_CACHE_MAXSIZE",
    "بيوكومونس_سيقريبو_سيقريبو_سيقريبو_LRU_CACHE_أقصى_حجم": "biocommons.seqrepo.seqrepo.SEQREPO_LRU_CACHE_MAXSIZE",
    "بيوكومونس_سيقريبو_فاستادير_فاستادير_سيقريبو_LRU_CACHE_أقصى_حجم": "biocommons.seqrepo.fastadir.fastadir.SEQREPO_LRU_CACHE_MAXSIZE",
    "بيوكومونس_سيقريبو_كلي_افتراضي_ينستانك_NAME_RO": "biocommons.seqrepo.cli.DEFAULT_INSTANCE_NAME_RO",
    "بيوكومونس_سيقريبو_كلي_افتراضي_ينستانك_NAME_RW": "biocommons.seqrepo.cli.DEFAULT_INSTANCE_NAME_RW",
    "بيوكومونس_سيقريبو_كلي_سيقريبو_ROOT_DIR": "biocommons.seqrepo.cli.SEQREPO_ROOT_DIR",
}

IMPORT_MODULES = ['biocommons', 'biocommons.seqrepo.cli', 'biocommons.seqrepo.config', 'biocommons.seqrepo.dataproxy', 'biocommons.seqrepo.fastadir.bases', 'biocommons.seqrepo.fastadir.fabgz', 'biocommons.seqrepo.fastadir.fastadir', 'biocommons.seqrepo.fastaiter.fastaiter', 'biocommons.seqrepo.seqaliasdb.seqaliasdb', 'biocommons.seqrepo.seqrepo', 'biocommons.seqrepo.utils']
IMPORT_CHECK = r"(?<![\w.])(?:biocommons)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BIOCOMMONS_SEQREPO_HELP = [
    "# biocommons_seqrepo - مكتبة biocommons للغة APL",
]

_BIOCOMMONS_SEQREPO_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _biocommons_seqrepo_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BIOCOMMONS_SEQREPO_CONSTS:
        return BIOCOMMONS_SEQREPO_CONSTS[word]
    if word in BIOCOMMONS_SEQREPO_FUNCS:
        return BIOCOMMONS_SEQREPO_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BIOCOMMONS_SEQREPO_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BIOCOMMONS_SEQREPO_TOKEN.sub(_biocommons_seqrepo_replace, text)
