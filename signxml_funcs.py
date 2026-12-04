"""مولّد تلقائياً — مكتبة signxml لـ APL.

مكتبة signxml للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية signxml، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SIGNXML_FUNCS = {
    "سيجنكسمل_الجوريثمس_ديجيست_الجوريثم": "signxml.algorithms.DigestAlgorithm",
    "سيجنكسمل_الجوريثمس_سيجناتور_كونستروكتيون_ميثود": "signxml.algorithms.SignatureConstructionMethod",
    "سيجنكسمل_الجوريثمس_سيجناتور_ميثود": "signxml.algorithms.SignatureMethod",
    "سيجنكسمل_الجوريثمس_فراجمينت_لوكوب_ميكسين": "signxml.algorithms.FragmentLookupMixin",
    "سيجنكسمل_الجوريثمس_فراجمينت_لوكوب_ميكسين_فروم_فراجمينت": "signxml.algorithms.FragmentLookupMixin.from_fragment",
    "سيجنكسمل_الجوريثمس_كانونيكاليزاتيون_ميثود": "signxml.algorithms.CanonicalizationMethod",
    "سيجنكسمل_الجوريثمس_ينفاليد_ينبوت_خطأ_ميكسين": "signxml.algorithms.InvalidInputErrorMixin",
    "سيجنكسمل_بروسيسور_XML_بروسيسور": "signxml.processor.XMLProcessor",
    "سيجنكسمل_بروسيسور_XML_بروسيسور_جلب_روت": "signxml.processor.XMLProcessor.get_root",
    "سيجنكسمل_بروسيسور_XML_بروسيسور_ستشيماس": "signxml.processor.XMLProcessor.schemas",
    "سيجنكسمل_بروسيسور_XML_سيجناتور_بروسيسور": "signxml.processor.XMLSignatureProcessor",
    "سيجنكسمل_سيجنير_XML_سيجنير": "signxml.signer.XMLSigner",
    "سيجنكسمل_سيجنير_XML_سيجنير_تشيك_ديبريكاتيد_ميثودس": "signxml.signer.XMLSigner.check_deprecated_methods",
    "سيجنكسمل_سيجنير_XML_سيجنير_سيجن": "signxml.signer.XMLSigner.sign",
    "سيجنكسمل_سيجنير_سيجناتور_ريفيرينك": "signxml.signer.SignatureReference",
    "سيجنكسمل_فيريفير_XML_فيريفير": "signxml.verifier.XMLVerifier",
    "سيجنكسمل_فيريفير_XML_فيريفير_تشيك_ديجيست_الج_يكسبيكتيد": "signxml.verifier.XMLVerifier.check_digest_alg_expected",
    "سيجنكسمل_فيريفير_XML_فيريفير_تشيك_سيجناتور_الج_يكسبيكتيد": "signxml.verifier.XMLVerifier.check_signature_alg_expected",
    "سيجنكسمل_فيريفير_XML_فيريفير_جلب_سيرت_سلسلة_فيريفير": "signxml.verifier.XMLVerifier.get_cert_chain_verifier",
    "سيجنكسمل_فيريفير_XML_فيريفير_فاليدات_ستشيما": "signxml.verifier.XMLVerifier.validate_schema",
    "سيجنكسمل_فيريفير_XML_فيريفير_فيريفي": "signxml.verifier.XMLVerifier.verify",
    "سيجنكسمل_فيريفير_سيجناتور_كونفيجوراتيون": "signxml.verifier.SignatureConfiguration",
    "سيجنكسمل_فيريفير_فيريفي_نتيجة": "signxml.verifier.VerifyResult",
    "سيجنكسمل_كساديس_كساديس_X_اد_ES_بروسيسور": "signxml.xades.xades.XAdESProcessor",
    "سيجنكسمل_كساديس_كساديس_X_اد_ES_بيانات_وبجيكت_فورمات": "signxml.xades.xades.XAdESDataObjectFormat",
    "سيجنكسمل_كساديس_كساديس_X_اد_ES_سيجناتور_بوليسي": "signxml.xades.xades.XAdESSignaturePolicy",
    "سيجنكسمل_كساديس_كساديس_X_اد_ES_سيجناتور_كونفيجوراتيون": "signxml.xades.xades.XAdESSignatureConfiguration",
    "سيجنكسمل_كساديس_كساديس_X_اد_ES_سيجنير": "signxml.xades.xades.XAdESSigner",
    "سيجنكسمل_كساديس_كساديس_X_اد_ES_سيجنير_أضف_بيانات_وبجيكت_فورمات": "signxml.xades.xades.XAdESSigner.add_data_object_format",
    "سيجنكسمل_كساديس_كساديس_X_اد_ES_سيجنير_أضف_سيجناتور_برودوكتيون_بلاك": "signxml.xades.xades.XAdESSigner.add_signature_production_place",
    "سيجنكسمل_كساديس_كساديس_X_اد_ES_سيجنير_أضف_سيجناتور_بوليسي_يدينتيفير": "signxml.xades.xades.XAdESSigner.add_signature_policy_identifier",
    "سيجنكسمل_كساديس_كساديس_X_اد_ES_سيجنير_أضف_سيجنير_رول": "signxml.xades.xades.XAdESSigner.add_signer_role",
    "سيجنكسمل_كساديس_كساديس_X_اد_ES_سيجنير_أضف_سيجنينج_سيرتيفيكات": "signxml.xades.xades.XAdESSigner.add_signing_certificate",
    "سيجنكسمل_كساديس_كساديس_X_اد_ES_سيجنير_أضف_سيجنينج_وقت": "signxml.xades.xades.XAdESSigner.add_signing_time",
    "سيجنكسمل_كساديس_كساديس_X_اد_ES_سيجنير_سيجن": "signxml.xades.xades.XAdESSigner.sign",
    "سيجنكسمل_كساديس_كساديس_X_اد_ES_فيريفي_نتيجة": "signxml.xades.xades.XAdESVerifyResult",
    "سيجنكسمل_كساديس_كساديس_X_اد_ES_فيريفير": "signxml.xades.xades.XAdESVerifier",
    "سيجنكسمل_كساديس_كساديس_X_اد_ES_فيريفير_فيريفي": "signxml.xades.xades.XAdESVerifier.verify",
    "سيجنكسمل_وتيل_X_509_سيرت_سلسلة_فيريفير": "signxml.util.X509CertChainVerifier",
    "سيجنكسمل_وتيل_X_509_سيرت_سلسلة_فيريفير_جلب_افتراضي_كا_بوليسي": "signxml.util.X509CertChainVerifier.get_default_ca_policy",
    "سيجنكسمل_وتيل_X_509_سيرت_سلسلة_فيريفير_جلب_افتراضي_ي_بوليسي": "signxml.util.X509CertChainVerifier.get_default_ee_policy",
    "سيجنكسمل_وتيل_X_509_سيرت_سلسلة_فيريفير_فاليدات_مفتاح_وساج": "signxml.util.X509CertChainVerifier.validate_key_usage",
    "سيجنكسمل_وتيل_X_509_سيرت_سلسلة_فيريفير_فيريفي": "signxml.util.X509CertChainVerifier.verify",
    "سيجنكسمل_وتيل_أضف_بيم_هيدير": "signxml.util.add_pem_header",
    "سيجنكسمل_وتيل_ب_شا_1": "signxml.util.p_sha1",
    "سيجنكسمل_وتيل_بايتات_إلى_لونج": "signxml.util.bytes_to_long",
    "سيجنكسمل_وتيل_بيتس_إلى_بايتات_ونيت": "signxml.util.bits_to_bytes_unit",
    "سيجنكسمل_وتيل_دس_تاج": "signxml.util.ds_tag",
    "سيجنكسمل_وتيل_دسيج_11_تاج": "signxml.util.dsig11_tag",
    "سيجنكسمل_وتيل_راو_ب_شا_1": "signxml.util.raw_p_sha1",
    "سيجنكسمل_وتيل_ستريب_بيم_هيدير": "signxml.util.strip_pem_header",
    "سيجنكسمل_وتيل_سيجنينج_سيتينجس": "signxml.util.SigningSettings",
    "سيجنكسمل_وتيل_كرر_بيم": "signxml.util.iterate_pem",
    "سيجنكسمل_وتيل_كساديس_141_تاج": "signxml.util.xades141_tag",
    "سيجنكسمل_وتيل_كساديس_تاج": "signxml.util.xades_tag",
    "سيجنكسمل_وتيل_لونج_إلى_بايتات": "signxml.util.long_to_bytes",
    "سيجنكسمل_وتيل_ناميسباك": "signxml.util.Namespace",
    "سيجنكسمل_وتيل_هماك_شا_1": "signxml.util.hmac_sha1",
    "سيجنكسمل_وتيل_يك_تاج": "signxml.util.ec_tag",
    "سيجنكسمل_وتيل_ينسور_بايتات": "signxml.util.ensure_bytes",
    "سيجنكسمل_وتيل_ينسور_نص": "signxml.util.ensure_str",
    "سيجنكسمل_يكستيرنال_سيجنينج_ريكويست": "signxml.external.SigningRequest",
    "سيجنكسمل_يكستيرنال_يكستيرنال_سيجنينج_مفتاح": "signxml.external.ExternalSigningKey",
    "سيجنكسمل_يكستيرنال_يكستيرنال_سيجنينج_مفتاح_بوبليك_مفتاح": "signxml.external.ExternalSigningKey.public_key",
    "سيجنكسمل_يكستيرنال_يكستيرنال_سيجنينج_مفتاح_سيجن": "signxml.external.ExternalSigningKey.sign",
    "سيجنكسمل_يكسيبتيونس_ريدوندانت_سيرت": "signxml.exceptions.RedundantCert",
    "سيجنكسمل_يكسيبتيونس_سيجن_XML_استثناء": "signxml.exceptions.SignXMLException",
    "سيجنكسمل_يكسيبتيونس_ينفاليد_ديجيست": "signxml.exceptions.InvalidDigest",
    "سيجنكسمل_يكسيبتيونس_ينفاليد_سيجناتور": "signxml.exceptions.InvalidSignature",
    "سيجنكسمل_يكسيبتيونس_ينفاليد_سيرتيفيكات": "signxml.exceptions.InvalidCertificate",
    "سيجنكسمل_يكسيبتيونس_ينفاليد_ينبوت": "signxml.exceptions.InvalidInput",
}

SIGNXML_CONSTS = {
    "سيجنكسمل_كساديس_كساديس_TYPE_تشيكينج": "signxml.xades.xades.TYPE_CHECKING",
    "سيجنكسمل_وتيل_PEM_فوتير": "signxml.util.PEM_FOOTER",
    "سيجنكسمل_وتيل_PEM_هيدير": "signxml.util.PEM_HEADER",
}

IMPORT_MODULES = ['signxml', 'signxml.algorithms', 'signxml.exceptions', 'signxml.external', 'signxml.processor', 'signxml.signer', 'signxml.util', 'signxml.verifier', 'signxml.xades.xades']
IMPORT_CHECK = r"(?<![\w.])(?:signxml)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SIGNXML_HELP = [
    "# signxml - مكتبة signxml للغة APL",
]

_SIGNXML_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _signxml_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SIGNXML_CONSTS:
        return SIGNXML_CONSTS[word]
    if word in SIGNXML_FUNCS:
        return SIGNXML_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SIGNXML_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SIGNXML_TOKEN.sub(_signxml_replace, text)
