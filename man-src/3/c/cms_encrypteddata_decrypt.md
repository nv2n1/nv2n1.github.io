---
title: "CMS_EncryptedData_decrypt(3)"
name: "cms_encrypteddata_decrypt"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cms_encrypteddata_decrypt/"
description: "CMS_EncryptedData_decrypt, CMS_EnvelopedData_decrypt – Decrypt CMS EncryptedData or EnvelopedData"
---

<p>CMS_EncryptedData_decrypt, CMS_EnvelopedData_decrypt – Decrypt CMS EncryptedData or EnvelopedData</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/cms.h&gt;
 int CMS_EncryptedData_decrypt(CMS_ContentInfo *cms,
                               const unsigned char *key, size_t keylen,
                               BIO *dcont, BIO *out, unsigned int flags);
 BIO *CMS_EnvelopedData_decrypt(CMS_EnvelopedData *env, BIO *detached_data,
                                EVP_PKEY *pkey, X509 *cert,
                                ASN1_OCTET_STRING *secret, unsigned int flags,
                                OSSL_LIB_CTX *libctx, const char *propq);</code></pre><h2>DESCRIPTION</h2>
<p><b>CMS_EncryptedData_decrypt()</b> decrypts a <i>cms</i> EncryptedData object using the symmetric <i>key</i> of size <i>keylen</i> bytes. AEAD cipher algorithms are not supported. <i>out</i> is a BIO to write the content to and <i>flags</i> is an optional set of flags. <i>dcont</i> is used in the rare case where the encrypted content is detached. It will normally be set to NULL.</p>
<p>The following flags can be passed in the <i>flags</i> parameter.</p>
<p>If the <b>CMS_TEXT</b> flag is set MIME headers for type &quot;text/plain&quot; are deleted from the content. If the content is not of type &quot;text/plain&quot; then an error is returned.</p>
<p><b>CMS_EnvelopedData_decrypt()</b> decrypts, similarly to <b>CMS_decrypt</b>(3), a CMS EnvelopedData object <i>env</i> using the symmetric key <i>secret</i> if it is not NULL, otherwise the private key of the recipient <i>pkey</i>. If <i>pkey</i> is given, it is recommended to provide also the associated certificate in <i>cert</i> - see <b>CMS_decrypt</b>(3) and the NOTES on <i>cert</i> there. The optional parameters <i>flags</i> and <i>dcont</i> are used as described above. The optional parameters library context <i>libctx</i> and property query <i>propq</i> are used when retrieving algorithms from providers.</p> <h2>RETURN VALUES</h2>
<p><b>CMS_EncryptedData_decrypt()</b> returns 0 if an error occurred otherwise returns 1.</p>
<p><b>CMS_EnvelopedData_decrypt()</b> returns NULL if an error occurred, otherwise a BIO containing the decrypted content.</p> <h2>SEE ALSO</h2>
<p><b>ERR_get_error</b>(3), <b>CMS_EncryptedData_encrypt</b>(3), <b>CMS_decrypt</b>(3)</p> <h2>HISTORY</h2>
<p><b>CMS_EnvelopedData_decrypt()</b> was added in OpenSSL 3.2.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2020-2026 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
