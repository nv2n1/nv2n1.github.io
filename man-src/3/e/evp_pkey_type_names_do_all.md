---
title: "EVP_PKEY_type_names_do_all(3)"
name: "evp_pkey_type_names_do_all"
section: "3"
letter: "e"
url: "/docs/linux/man/3-evp_pkey_type_names_do_all/"
description: "EVP_PKEY_is_a, EVP_PKEY_can_sign, EVP_PKEY_type_names_do_all, EVP_PKEY_get0_type_name, EVP_PKEY_get0_description, EVP_PKEY_get0_provider – key type and capabilities functions"
---

<p>EVP_PKEY_is_a, EVP_PKEY_can_sign, EVP_PKEY_type_names_do_all, EVP_PKEY_get0_type_name, EVP_PKEY_get0_description, EVP_PKEY_get0_provider – key type and capabilities functions</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/evp.h&gt;
 int EVP_PKEY_is_a(const EVP_PKEY *pkey, const char *name);
 int EVP_PKEY_can_sign(const EVP_PKEY *pkey);
 int EVP_PKEY_type_names_do_all(const EVP_PKEY *pkey,
                                void (*fn)(const char *name, void *data),
                                void *data);
 const char *EVP_PKEY_get0_type_name(const EVP_PKEY *key);
 const char *EVP_PKEY_get0_description(const EVP_PKEY *key);
 const OSSL_PROVIDER *EVP_PKEY_get0_provider(const EVP_PKEY *key);</code></pre><h2>DESCRIPTION</h2>
<p><b>EVP_PKEY_is_a()</b> checks if the key type of <i>pkey</i> is <i>name</i>.</p>
<p><b>EVP_PKEY_can_sign()</b> checks if the functionality for the key type of <i>pkey</i> supports signing. No other check is done, such as whether <i>pkey</i> contains a private key.</p>
<p><b>EVP_PKEY_type_names_do_all()</b> traverses all names for <i>pkey</i>'s key type, and calls <i>fn</i> with each name and <i>data</i>. For example, an RSA <b>EVP_PKEY</b> may be named both &quot;RSA&quot; and &quot;rsaEncryption&quot;. The order of the names depends on the provider implementation that holds the key.</p>
<p><b>EVP_PKEY_get0_type_name()</b> returns the first key type name that is found for the given <i>pkey</i>. Note that the <i>pkey</i> may have multiple synonyms associated with it. In this case it depends on the provider implementation that holds the key which one will be returned. Ownership of the returned string is retained by the <i>pkey</i> object and should not be freed by the caller.</p>
<p><b>EVP_PKEY_get0_description()</b> returns a description of the type of <b>EVP_PKEY</b>, meant for display and human consumption. The description is at the discretion of the key type implementation.</p>
<p><b>EVP_PKEY_get0_provider()</b> returns the provider of the <b>EVP_PKEY</b>'s <b>EVP_KEYMGMT</b>(3).</p> <h2>RETURN VALUES</h2>
<p><b>EVP_PKEY_is_a()</b> returns 1 if <i>pkey</i> has the key type <i>name</i>, otherwise 0.</p>
<p><b>EVP_PKEY_can_sign()</b> returns 1 if the <i>pkey</i> key type functionality supports signing, otherwise 0.</p>
<p><b>EVP_PKEY_get0_type_name()</b> returns the name that is found or NULL on error.</p>
<p><b>EVP_PKEY_get0_description()</b> returns the description if found or NULL if not.</p>
<p><b>EVP_PKEY_get0_provider()</b> returns the provider if found or NULL if not.</p>
<p><b>EVP_PKEY_type_names_do_all()</b> returns 1 if the callback was called for all names. A return value of 0 means that the callback was not called for any names.</p> <h2>EXAMPLES</h2> <h3><b>EVP_PKEY_is_a()</b></h3>
<p>The loaded providers and what key types they support will ultimately determine what <i>name</i> is possible to use with <b>EVP_PKEY_is_a()</b>. We do know that the default provider supports RSA, DH, DSA and EC keys, so we can use this as an crude example:</p>

<pre> #include &lt;openssl/evp.h&gt;
 ...
     /* |pkey| is an EVP_PKEY* */
     if (EVP_PKEY_is_a(pkey, &quot;RSA&quot;)) {
         BIGNUM *modulus = NULL;
         if (EVP_PKEY_get_bn_param(pkey, &quot;n&quot;, &amp;modulus))
             /* do whatever with the modulus */
         BN_free(modulus);
     }
</pre> <h3><b>EVP_PKEY_can_sign()</b></h3>
<pre> #include &lt;openssl/evp.h&gt;
 ...
     /* |pkey| is an EVP_PKEY* */
     if (!EVP_PKEY_can_sign(pkey)) {
         fprintf(stderr, &quot;Not a signing key!&quot;);
         exit(1);
     }
     /* Sign something... */
</pre> <h2>HISTORY</h2>
<p>The functions described here were added in OpenSSL 3.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2020-2021 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
