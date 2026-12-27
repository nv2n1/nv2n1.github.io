---
title: "EVP_PKEY_CTX_new_from_pkey(3)"
name: "evp_pkey_ctx_new_from_pkey"
section: "3"
letter: "e"
url: "/docs/linux/man/3-evp_pkey_ctx_new_from_pkey/"
description: "EVP_PKEY_CTX_new, EVP_PKEY_CTX_new_id, EVP_PKEY_CTX_new_from_name, EVP_PKEY_CTX_new_from_pkey, EVP_PKEY_CTX_dup, EVP_PKEY_CTX_free, EVP_PKEY_CTX_is_a – public key algorithm context functions"
---

<p>EVP_PKEY_CTX_new, EVP_PKEY_CTX_new_id, EVP_PKEY_CTX_new_from_name, EVP_PKEY_CTX_new_from_pkey, EVP_PKEY_CTX_dup, EVP_PKEY_CTX_free, EVP_PKEY_CTX_is_a – public key algorithm context functions</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/evp.h&gt;
 EVP_PKEY_CTX *EVP_PKEY_CTX_new(EVP_PKEY *pkey, ENGINE *e);
 EVP_PKEY_CTX *EVP_PKEY_CTX_new_id(int id, ENGINE *e);
 EVP_PKEY_CTX *EVP_PKEY_CTX_new_from_name(OSSL_LIB_CTX *libctx,
                                          const char *name,
                                          const char *propquery);
 EVP_PKEY_CTX *EVP_PKEY_CTX_new_from_pkey(OSSL_LIB_CTX *libctx,
                                          EVP_PKEY *pkey,
                                          const char *propquery);
 EVP_PKEY_CTX *EVP_PKEY_CTX_dup(const EVP_PKEY_CTX *ctx);
 void EVP_PKEY_CTX_free(EVP_PKEY_CTX *ctx);
 int EVP_PKEY_CTX_is_a(EVP_PKEY_CTX *ctx, const char *keytype);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>EVP_PKEY_CTX_new()</b> function allocates public key algorithm context using the <i>pkey</i> key type. <i>e</i> <b>must</b> be NULL.</p>
<p>The <b>EVP_PKEY_CTX_new_id()</b> function allocates public key algorithm context using the key type specified by <i>id</i>. <i>e</i> <b>must</b> be NULL.</p>
<p>The <b>EVP_PKEY_CTX_new_from_name()</b> function allocates a public key algorithm context using the library context <i>libctx</i> (see <b>OSSL_LIB_CTX</b>(3)), the key type specified by <i>name</i> and the property query <i>propquery</i>. None of the arguments are duplicated, so they must remain unchanged for the lifetime of the returned <b>EVP_PKEY_CTX</b> or of any of its duplicates. Read further about the possible names in &quot;NOTES&quot; below.</p>
<p>The <b>EVP_PKEY_CTX_new_from_pkey()</b> function allocates a public key algorithm context using the library context <i>libctx</i> (see <b>OSSL_LIB_CTX</b>(3)) and the algorithm specified by <i>pkey</i> and the property query <i>propquery</i>. None of the arguments are duplicated, so they must remain unchanged for the lifetime of the returned <b>EVP_PKEY_CTX</b> or any of its duplicates.</p>
<p><b>EVP_PKEY_CTX_new_id()</b> and <b>EVP_PKEY_CTX_new_from_name()</b> are normally used when no <b>EVP_PKEY</b> structure is associated with the operations, for example during parameter generation or key generation for some algorithms. The key returned by <b>EVP_PKEY_generate</b>(3) is not associated with the generation context. To perform operations using that key, create a new context with <b>EVP_PKEY_CTX_new_from_pkey</b>(3).</p>
<p><b>EVP_PKEY_CTX_dup()</b> duplicates the context <i>ctx</i>. It is not supported for a keygen operation. It is however possible to duplicate a context freshly created via any of the above &quot;new&quot; functions, provided <b>EVP_PKEY_keygen_init</b>(3) has not yet been called on the source context, and then use the copy for key generation.</p>
<p><b>EVP_PKEY_CTX_free()</b> frees up the context <i>ctx</i>. If <i>ctx</i> is NULL, nothing is done.</p>
<p><b>EVP_PKEY_is_a()</b> checks if the key type associated with <i>ctx</i> is <i>keytype</i>.</p> <h2>NOTES</h2> <h3>On <b>EVP_PKEY_CTX</b></h3>
<p>The <b>EVP_PKEY_CTX</b> structure is an opaque public key algorithm context used by the OpenSSL high-level public key API. Contexts <b>MUST NOT</b> be shared between threads: that is it is not permissible to use the same context simultaneously in two threads.</p> <h3>On Key Types</h3>
<p>We mention &quot;key type&quot; in this manual, which is the same as &quot;algorithm&quot; in most cases, allowing either term to be used interchangeably. There are algorithms where the <i>key type</i> and the <i>algorithm</i> of the operations that use the keys are not the same, such as EC keys being used for ECDSA and ECDH operations.</p>
<p>Key types are given in two different manners:</p>
<dl> 
<dt>Legacy NID or EVP_PKEY type</dt> 
<dd>This is the <i>id</i> used with <b>EVP_PKEY_CTX_new_id()</b>. <p>These are <b>EVP_PKEY_RSA</b>, <b>EVP_PKEY_RSA_PSS</b>, <b>EVP_PKEY_DSA</b>, <b>EVP_PKEY_DH</b>, <b>EVP_PKEY_EC</b>, <b>EVP_PKEY_SM2</b>, <b>EVP_PKEY_X25519</b>, <b>EVP_PKEY_X448</b>, and are used by legacy methods.</p> </dd> 
<dt>Name strings</dt> 
<dd>This is the <i>name</i> used with <b>EVP_PKEY_CTX_new_from_name()</b>. <p>These are names like &quot;RSA&quot;, &quot;DSA&quot;, and what's available depends on what providers are currently accessible.</p> <p>The OpenSSL providers offer a set of key types available this way, please see <b>OSSL_PROVIDER-FIPS</b>(7) and <b>OSSL_PROVIDER-default</b>(7) and related documentation for more information.</p> </dd>
</dl> <h2>RETURN VALUES</h2>
<p><b>EVP_PKEY_CTX_new()</b>, <b>EVP_PKEY_CTX_new_id()</b> and <b>EVP_PKEY_CTX_dup()</b> return either the newly allocated <b>EVP_PKEY_CTX</b> structure or <b>NULL</b> if an error occurred.</p>
<p><b>EVP_PKEY_CTX_free()</b> does not return a value.</p>
<p><b>EVP_PKEY_CTX_is_a()</b> returns 1 for true and 0 for false.</p> <h2>SEE ALSO</h2>
<p><b>EVP_PKEY_new</b>(3)</p> <h2>HISTORY</h2>
<p>The <b>EVP_PKEY_CTX_new()</b>, <b>EVP_PKEY_CTX_new_id()</b>, <b>EVP_PKEY_CTX_dup()</b> and <b>EVP_PKEY_CTX_free()</b> functions were added in OpenSSL 1.0.0.</p>
<p>The <b>EVP_PKEY_CTX_new_from_name()</b> and <b>EVP_PKEY_CTX_new_from_pkey()</b> functions were added in OpenSSL 3.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2006-2026 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
