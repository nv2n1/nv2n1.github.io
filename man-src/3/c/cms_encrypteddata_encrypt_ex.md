---
title: "CMS_EncryptedData_encrypt_ex(3)"
name: "cms_encrypteddata_encrypt_ex"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cms_encrypteddata_encrypt_ex/"
description: "CMS_EncryptedData_encrypt_ex, CMS_EncryptedData_encrypt – Create CMS EncryptedData"
---

<p>CMS_EncryptedData_encrypt_ex, CMS_EncryptedData_encrypt – Create CMS EncryptedData</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/cms.h&gt;
 CMS_ContentInfo *CMS_EncryptedData_encrypt_ex(BIO *in,
                                               const EVP_CIPHER *cipher,
                                               const unsigned char *key,
                                               size_t keylen,
                                               unsigned int flags,
                                               OSSL_LIB_CTX *ctx,
                                               const char *propq);
 CMS_ContentInfo *CMS_EncryptedData_encrypt(BIO *in,
     const EVP_CIPHER *cipher, const unsigned char *key, size_t keylen,
     unsigned int flags);</code></pre><h2>DESCRIPTION</h2>
<p><b>CMS_EncryptedData_encrypt_ex()</b> creates a <b>CMS_ContentInfo</b> structure with a type <b>NID_pkcs7_encrypted</b>. <i>in</i> is a BIO containing the data to encrypt using <i>cipher</i> and the encryption key <i>key</i> of size <i>keylen</i> bytes. The library context <i>libctx</i> and the property query <i>propq</i> are used when retrieving algorithms from providers. <i>flags</i> is a set of optional flags.</p>
<p>The <i>flags</i> field supports the options <b>CMS_DETACHED</b>, <b>CMS_STREAM</b> and <b>CMS_PARTIAL</b>. Internally <b>CMS_final()</b> is called unless <b>CMS_STREAM</b> and/or <b>CMS_PARTIAL</b> is specified.</p>
<p>The algorithm passed in the <i>cipher</i> parameter must support ASN1 encoding of its parameters. AEAD cipher algorithms are not supported.</p>
<p>The <b>CMS_ContentInfo</b> structure can be freed using <b>CMS_ContentInfo_free</b>(3).</p>
<p><b>CMS_EncryptedData_encrypt()</b> is similar to <b>CMS_EncryptedData_encrypt_ex()</b> but uses default values of NULL for the library context <i>libctx</i> and the property query <i>propq</i>.</p> <h2>RETURN VALUES</h2>
<p>If the allocation fails, <b>CMS_EncryptedData_encrypt_ex()</b> and <b>CMS_EncryptedData_encrypt()</b> return NULL and set an error code that can be obtained by <b>ERR_get_error</b>(3). Otherwise they return a pointer to the newly allocated structure.</p> <h2>SEE ALSO</h2>
<p><b>ERR_get_error</b>(3), <b>CMS_final</b>(3), <b>CMS_EncryptedData_decrypt</b>(3)</p> <h2>HISTORY</h2>
<p>The <b>CMS_EncryptedData_encrypt_ex()</b> method was added in OpenSSL 3.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2020-2021 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
