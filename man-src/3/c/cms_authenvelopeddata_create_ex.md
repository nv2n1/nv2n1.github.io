---
title: "CMS_AuthEnvelopedData_create_ex(3)"
name: "cms_authenvelopeddata_create_ex"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cms_authenvelopeddata_create_ex/"
description: "CMS_EnvelopedData_create_ex, CMS_EnvelopedData_create, CMS_AuthEnvelopedData_create, CMS_AuthEnvelopedData_create_ex – Create CMS envelope"
---

<p>CMS_EnvelopedData_create_ex, CMS_EnvelopedData_create, CMS_AuthEnvelopedData_create, CMS_AuthEnvelopedData_create_ex – Create CMS envelope</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/cms.h&gt;
 CMS_ContentInfo *
 CMS_EnvelopedData_create_ex(const EVP_CIPHER *cipher, OSSL_LIB_CTX *libctx,
                             const char *propq);
 CMS_ContentInfo *CMS_EnvelopedData_create(const EVP_CIPHER *cipher);
 CMS_ContentInfo *
 CMS_AuthEnvelopedData_create_ex(const EVP_CIPHER *cipher, OSSL_LIB_CTX *libctx,
                                 const char *propq);
 CMS_ContentInfo *CMS_AuthEnvelopedData_create(const EVP_CIPHER *cipher);</code></pre><h2>DESCRIPTION</h2>
<p><b>CMS_EnvelopedData_create_ex()</b> creates a <b>CMS_ContentInfo</b> structure with a type <b>NID_pkcs7_enveloped</b>. <i>cipher</i> is the symmetric cipher to use. The library context <i>libctx</i> and the property query <i>propq</i> are used when retrieving algorithms from providers.</p>
<p><b>CMS_AuthEnvelopedData_create_ex()</b> creates a <b>CMS_ContentInfo</b> structure with a type <b>NID_id_smime_ct_authEnvelopedData</b>. <b>cipher</b> is the symmetric AEAD cipher to use. Currently only AES variants with GCM mode are supported. The library context <i>libctx</i> and the property query <i>propq</i> are used when retrieving algorithms from providers.</p>
<p>The algorithm passed in the <i>cipher</i> parameter must support ASN1 encoding of its parameters.</p>
<p>The recipients can be added later using <b>CMS_add1_recipient_cert</b>(3) or <b>CMS_add0_recipient_key</b>(3).</p>
<p>The <b>CMS_ContentInfo</b> structure needs to be finalized using <b>CMS_final</b>(3) and then freed using <b>CMS_ContentInfo_free</b>(3).</p>
<p><b>CMS_EnvelopedData_create()</b> and <b>CMS_AuthEnvelopedData_create()</b> are similar to <b>CMS_EnvelopedData_create_ex()</b> and <b>CMS_AuthEnvelopedData_create_ex()</b> but use default values of NULL for the library context <i>libctx</i> and the property query <i>propq</i>.</p> <h2>NOTES</h2>
<p>Although <b>CMS_EnvelopedData_create_ex()</b>, and <b>CMS_EnvelopedData_create()</b>, <b>CMS_AuthEnvelopedData_create_ex()</b>, and <b>CMS_AuthEnvelopedData_create()</b> allocate a new <b>CMS_ContentInfo</b> structure, they are not usually used in applications. The wrappers <b>CMS_encrypt</b>(3) and <b>CMS_decrypt</b>(3) are often used instead.</p> <h2>RETURN VALUES</h2>
<p>If the allocation fails, <b>CMS_EnvelopedData_create_ex()</b>, <b>CMS_EnvelopedData_create()</b>, <b>CMS_AuthEnvelopedData_create_ex()</b>, <b>CMS_AuthEnvelopedData_create()</b>, <b>CMS_AuthEnvelopedData_create()</b>, and <b>CMS_AuthEnvelopedData_create_ex()</b> return NULL and set an error code that can be obtained by <b>ERR_get_error</b>(3). Otherwise, they return a pointer to the newly allocated structure.</p> <h2>SEE ALSO</h2>
<p><b>ERR_get_error</b>(3), <b>CMS_encrypt</b>(3), <b>CMS_decrypt</b>(3), <b>CMS_final</b>(3), <b>CMS_sign_ex</b>(3), <b>CMS_encrypt_ex</b>(3)</p> <h2>HISTORY</h2>
<p>The <b>CMS_EnvelopedData_create_ex()</b> method was added in OpenSSL 3.0.</p>
<p><b>CMS_AuthEnvelopedData_create()</b> and <b>CMS_AuthEnvelopedData_create_ex()</b> were added in OpenSSL 3.5.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2020-2025 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
