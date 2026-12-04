# مكتبة signxml للغة APL

مكتبة signxml للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `signxml`.

## التثبيت

```
عمار مكتبة تحميل signxml
```

أو من داخل مشروعك:

```apl
استورد signxml
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `signxml`، فلازم تكون متسطبة:

```
pip install signxml
```

## الكلمات اللي بتضيفها

**74 عنصراً عربياً** (الدوال: 71، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سيجنكسمل_الجوريثمس_ديجيست_الجوريثم` | `signxml.algorithms.DigestAlgorithm` | دالة |
| `سيجنكسمل_الجوريثمس_سيجناتور_كونستروكتيون_ميثود` | `signxml.algorithms.SignatureConstructionMethod` | دالة |
| `سيجنكسمل_الجوريثمس_سيجناتور_ميثود` | `signxml.algorithms.SignatureMethod` | دالة |
| `سيجنكسمل_الجوريثمس_فراجمينت_لوكوب_ميكسين` | `signxml.algorithms.FragmentLookupMixin` | دالة |
| `سيجنكسمل_الجوريثمس_فراجمينت_لوكوب_ميكسين_فروم_فراجمينت` | `signxml.algorithms.FragmentLookupMixin.from_fragment` | دالة |
| `سيجنكسمل_الجوريثمس_كانونيكاليزاتيون_ميثود` | `signxml.algorithms.CanonicalizationMethod` | دالة |
| `سيجنكسمل_الجوريثمس_ينفاليد_ينبوت_خطأ_ميكسين` | `signxml.algorithms.InvalidInputErrorMixin` | دالة |
| `سيجنكسمل_بروسيسور_XML_بروسيسور` | `signxml.processor.XMLProcessor` | دالة |
| `سيجنكسمل_بروسيسور_XML_بروسيسور_جلب_روت` | `signxml.processor.XMLProcessor.get_root` | دالة |
| `سيجنكسمل_بروسيسور_XML_بروسيسور_ستشيماس` | `signxml.processor.XMLProcessor.schemas` | دالة |
| `سيجنكسمل_بروسيسور_XML_سيجناتور_بروسيسور` | `signxml.processor.XMLSignatureProcessor` | دالة |
| `سيجنكسمل_سيجنير_XML_سيجنير` | `signxml.signer.XMLSigner` | دالة |
| `سيجنكسمل_سيجنير_XML_سيجنير_تشيك_ديبريكاتيد_ميثودس` | `signxml.signer.XMLSigner.check_deprecated_methods` | دالة |
| `سيجنكسمل_سيجنير_XML_سيجنير_سيجن` | `signxml.signer.XMLSigner.sign` | دالة |
| `سيجنكسمل_سيجنير_سيجناتور_ريفيرينك` | `signxml.signer.SignatureReference` | دالة |
| `سيجنكسمل_فيريفير_XML_فيريفير` | `signxml.verifier.XMLVerifier` | دالة |
| `سيجنكسمل_فيريفير_XML_فيريفير_تشيك_ديجيست_الج_يكسبيكتيد` | `signxml.verifier.XMLVerifier.check_digest_alg_expected` | دالة |
| `سيجنكسمل_فيريفير_XML_فيريفير_تشيك_سيجناتور_الج_يكسبيكتيد` | `signxml.verifier.XMLVerifier.check_signature_alg_expected` | دالة |
| `سيجنكسمل_فيريفير_XML_فيريفير_جلب_سيرت_سلسلة_فيريفير` | `signxml.verifier.XMLVerifier.get_cert_chain_verifier` | دالة |
| `سيجنكسمل_فيريفير_XML_فيريفير_فاليدات_ستشيما` | `signxml.verifier.XMLVerifier.validate_schema` | دالة |
| `سيجنكسمل_فيريفير_XML_فيريفير_فيريفي` | `signxml.verifier.XMLVerifier.verify` | دالة |
| `سيجنكسمل_فيريفير_سيجناتور_كونفيجوراتيون` | `signxml.verifier.SignatureConfiguration` | دالة |
| `سيجنكسمل_فيريفير_فيريفي_نتيجة` | `signxml.verifier.VerifyResult` | دالة |
| `سيجنكسمل_كساديس_كساديس_X_اد_ES_بروسيسور` | `signxml.xades.xades.XAdESProcessor` | دالة |
| `سيجنكسمل_كساديس_كساديس_X_اد_ES_بيانات_وبجيكت_فورمات` | `signxml.xades.xades.XAdESDataObjectFormat` | دالة |
| `سيجنكسمل_كساديس_كساديس_X_اد_ES_سيجناتور_بوليسي` | `signxml.xades.xades.XAdESSignaturePolicy` | دالة |
| `سيجنكسمل_كساديس_كساديس_X_اد_ES_سيجناتور_كونفيجوراتيون` | `signxml.xades.xades.XAdESSignatureConfiguration` | دالة |
| `سيجنكسمل_كساديس_كساديس_X_اد_ES_سيجنير` | `signxml.xades.xades.XAdESSigner` | دالة |
| `سيجنكسمل_كساديس_كساديس_X_اد_ES_سيجنير_أضف_بيانات_وبجيكت_فورمات` | `signxml.xades.xades.XAdESSigner.add_data_object_format` | دالة |
| `سيجنكسمل_كساديس_كساديس_X_اد_ES_سيجنير_أضف_سيجناتور_برودوكتيون_بلاك` | `signxml.xades.xades.XAdESSigner.add_signature_production_place` | دالة |
| `سيجنكسمل_كساديس_كساديس_X_اد_ES_سيجنير_أضف_سيجناتور_بوليسي_يدينتيفير` | `signxml.xades.xades.XAdESSigner.add_signature_policy_identifier` | دالة |
| `سيجنكسمل_كساديس_كساديس_X_اد_ES_سيجنير_أضف_سيجنير_رول` | `signxml.xades.xades.XAdESSigner.add_signer_role` | دالة |
| `سيجنكسمل_كساديس_كساديس_X_اد_ES_سيجنير_أضف_سيجنينج_سيرتيفيكات` | `signxml.xades.xades.XAdESSigner.add_signing_certificate` | دالة |
| `سيجنكسمل_كساديس_كساديس_X_اد_ES_سيجنير_أضف_سيجنينج_وقت` | `signxml.xades.xades.XAdESSigner.add_signing_time` | دالة |
| `سيجنكسمل_كساديس_كساديس_X_اد_ES_سيجنير_سيجن` | `signxml.xades.xades.XAdESSigner.sign` | دالة |
| `سيجنكسمل_كساديس_كساديس_X_اد_ES_فيريفي_نتيجة` | `signxml.xades.xades.XAdESVerifyResult` | دالة |
| `سيجنكسمل_كساديس_كساديس_X_اد_ES_فيريفير` | `signxml.xades.xades.XAdESVerifier` | دالة |
| `سيجنكسمل_كساديس_كساديس_X_اد_ES_فيريفير_فيريفي` | `signxml.xades.xades.XAdESVerifier.verify` | دالة |
| `سيجنكسمل_وتيل_X_509_سيرت_سلسلة_فيريفير` | `signxml.util.X509CertChainVerifier` | دالة |
| `سيجنكسمل_وتيل_X_509_سيرت_سلسلة_فيريفير_جلب_افتراضي_كا_بوليسي` | `signxml.util.X509CertChainVerifier.get_default_ca_policy` | دالة |
| `سيجنكسمل_وتيل_X_509_سيرت_سلسلة_فيريفير_جلب_افتراضي_ي_بوليسي` | `signxml.util.X509CertChainVerifier.get_default_ee_policy` | دالة |
| `سيجنكسمل_وتيل_X_509_سيرت_سلسلة_فيريفير_فاليدات_مفتاح_وساج` | `signxml.util.X509CertChainVerifier.validate_key_usage` | دالة |
| `سيجنكسمل_وتيل_X_509_سيرت_سلسلة_فيريفير_فيريفي` | `signxml.util.X509CertChainVerifier.verify` | دالة |
| `سيجنكسمل_وتيل_أضف_بيم_هيدير` | `signxml.util.add_pem_header` | دالة |
| `سيجنكسمل_وتيل_ب_شا_1` | `signxml.util.p_sha1` | دالة |
| `سيجنكسمل_وتيل_بايتات_إلى_لونج` | `signxml.util.bytes_to_long` | دالة |
| `سيجنكسمل_وتيل_بيتس_إلى_بايتات_ونيت` | `signxml.util.bits_to_bytes_unit` | دالة |
| `سيجنكسمل_وتيل_دس_تاج` | `signxml.util.ds_tag` | دالة |
| `سيجنكسمل_وتيل_دسيج_11_تاج` | `signxml.util.dsig11_tag` | دالة |
| `سيجنكسمل_وتيل_راو_ب_شا_1` | `signxml.util.raw_p_sha1` | دالة |
| `سيجنكسمل_وتيل_ستريب_بيم_هيدير` | `signxml.util.strip_pem_header` | دالة |
| `سيجنكسمل_وتيل_سيجنينج_سيتينجس` | `signxml.util.SigningSettings` | دالة |
| `سيجنكسمل_وتيل_كرر_بيم` | `signxml.util.iterate_pem` | دالة |
| `سيجنكسمل_وتيل_كساديس_141_تاج` | `signxml.util.xades141_tag` | دالة |
| `سيجنكسمل_وتيل_كساديس_تاج` | `signxml.util.xades_tag` | دالة |
| `سيجنكسمل_وتيل_لونج_إلى_بايتات` | `signxml.util.long_to_bytes` | دالة |
| `سيجنكسمل_وتيل_ناميسباك` | `signxml.util.Namespace` | دالة |
| `سيجنكسمل_وتيل_هماك_شا_1` | `signxml.util.hmac_sha1` | دالة |
| `سيجنكسمل_وتيل_يك_تاج` | `signxml.util.ec_tag` | دالة |
| `سيجنكسمل_وتيل_ينسور_بايتات` | `signxml.util.ensure_bytes` | دالة |
| `سيجنكسمل_وتيل_ينسور_نص` | `signxml.util.ensure_str` | دالة |
| `سيجنكسمل_يكستيرنال_سيجنينج_ريكويست` | `signxml.external.SigningRequest` | دالة |
| `سيجنكسمل_يكستيرنال_يكستيرنال_سيجنينج_مفتاح` | `signxml.external.ExternalSigningKey` | دالة |
| `سيجنكسمل_يكستيرنال_يكستيرنال_سيجنينج_مفتاح_بوبليك_مفتاح` | `signxml.external.ExternalSigningKey.public_key` | دالة |
| `سيجنكسمل_يكستيرنال_يكستيرنال_سيجنينج_مفتاح_سيجن` | `signxml.external.ExternalSigningKey.sign` | دالة |
| `سيجنكسمل_يكسيبتيونس_ريدوندانت_سيرت` | `signxml.exceptions.RedundantCert` | دالة |
| `سيجنكسمل_يكسيبتيونس_سيجن_XML_استثناء` | `signxml.exceptions.SignXMLException` | دالة |
| `سيجنكسمل_يكسيبتيونس_ينفاليد_ديجيست` | `signxml.exceptions.InvalidDigest` | دالة |
| `سيجنكسمل_يكسيبتيونس_ينفاليد_سيجناتور` | `signxml.exceptions.InvalidSignature` | دالة |
| `سيجنكسمل_يكسيبتيونس_ينفاليد_سيرتيفيكات` | `signxml.exceptions.InvalidCertificate` | دالة |
| `سيجنكسمل_يكسيبتيونس_ينفاليد_ينبوت` | `signxml.exceptions.InvalidInput` | دالة |
| `سيجنكسمل_كساديس_كساديس_TYPE_تشيكينج` | `signxml.xades.xades.TYPE_CHECKING` | ثابت |
| `سيجنكسمل_وتيل_PEM_فوتير` | `signxml.util.PEM_FOOTER` | ثابت |
| `سيجنكسمل_وتيل_PEM_هيدير` | `signxml.util.PEM_HEADER` | ثابت |
