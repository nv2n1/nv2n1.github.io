---
title: "EVP_PKEY_derive_set_peer_ex(3)"
name: "evp_pkey_derive_set_peer_ex"
section: "3"
letter: "e"
url: "/docs/linux/man/3-evp_pkey_derive_set_peer_ex/"
description: "EVP_PKEY_derive_init, EVP_PKEY_derive_init_ex, EVP_PKEY_derive_set_peer_ex, EVP_PKEY_derive_set_peer, EVP_PKEY_derive, EVP_PKEY_derive_SKEY – derive public key algorithm shared secret"
---

<p>EVP_PKEY_derive_init, EVP_PKEY_derive_init_ex, EVP_PKEY_derive_set_peer_ex, EVP_PKEY_derive_set_peer, EVP_PKEY_derive, EVP_PKEY_derive_SKEY – derive public key algorithm shared secret</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/evp.h&gt;
 int EVP_PKEY_derive_init(EVP_PKEY_CTX *ctx);
 int EVP_PKEY_derive_init_ex(EVP_PKEY_CTX *ctx, const OSSL_PARAM params[]);
 int EVP_PKEY_derive_set_peer_ex(EVP_PKEY_CTX *ctx, EVP_PKEY *peer,
                                 int validate_peer);
 int EVP_PKEY_derive_set_peer(EVP_PKEY_CTX *ctx, EVP_PKEY *peer);
 int EVP_PKEY_derive(EVP_PKEY_CTX *ctx, unsigned char *key, size_t *keylen);
 EVP_SKEY *EVP_PKEY_derive_SKEY(EVP_PKEY_CTX *ctx, EVP_SKEYMGMT *mgmt,
                                const char *key_type, const char *propquery,
                                size_t keylen, const OSSL_PARAM params[]);</code></pre><h2>DESCRIPTION</h2>
<p><b>EVP_PKEY_derive_init()</b> initializes a public key algorithm context <i>ctx</i> for shared secret derivation using the algorithm given when the context was created using <b>EVP_PKEY_CTX_new</b>(3) or variants thereof. The algorithm is used to fetch a <b>EVP_KEYEXCH</b> method implicitly, see &quot;Implicit fetch&quot; in <b>provider</b>(7) for more information about implicit fetches.</p>
<p><b>EVP_PKEY_derive_init_ex()</b> is the same as <b>EVP_PKEY_derive_init()</b> but additionally sets the passed parameters <i>params</i> on the context before returning.</p>
<p><b>EVP_PKEY_derive_set_peer_ex()</b> sets the peer key: this will normally be a public key. The <i>validate_peer</i> will validate the public key if this value is non zero.</p>
<p><b>EVP_PKEY_derive_set_peer()</b> is similar to <b>EVP_PKEY_derive_set_peer_ex()</b> with <i>validate_peer</i> set to 1.</p>
<p><b>EVP_PKEY_derive()</b> derives a shared secret using <i>ctx</i>. If <i>key</i> is NULL then the maximum size of the output buffer is written to the <i>keylen</i> parameter. If <i>key</i> is not NULL then before the call the <i>keylen</i> parameter should contain the length of the <i>key</i> buffer, if the call is successful the shared secret is written to <i>key</i> and the amount of data written to <i>keylen</i>.</p>
<p><b>EVP_PKEY_derive_SKEY()</b> is similar to <b>EVP_PKEY_derive()</b> but returns an <b>EVP_SKEY</b> object that stores the opaque data for the derived key. If <b>EVP_SKEYMGMT</b> argument is passed, it would be explicitly used for the <b>EVP_SKEY</b> creation. Otherwise the <b>EVP_SKEYMGMT</b> object used for <b>EVP_SKEY</b> will be fetched according to <i>skeymgmtname</i> and <i>propquery</i>. If <i>skeymgmtname</i> is NULL, the name matching the key exchange method name is assumed.</p> <h2>NOTES</h2>
<p>After the call to <b>EVP_PKEY_derive_init()</b>, algorithm specific control operations can be performed to set any appropriate parameters for the operation.</p>
<p>The function <b>EVP_PKEY_derive()</b> can be called more than once on the same context if several operations are performed using the same parameters.</p> <h2>RETURN VALUES</h2>
<p><b>EVP_PKEY_derive_init()</b> and <b>EVP_PKEY_derive()</b> return 1 for success and 0 or a negative value for failure. In particular a return value of -2 indicates the operation is not supported by the public key algorithm.</p>
<p><b>EVP_PKEY_derive_SKEY()</b> returns a freshly created <b>EVP_SKEY</b> object on success or NULL on failure.</p> <h2>EXAMPLES</h2>
<p>Derive shared secret (for example DH or EC keys):</p>

<pre> #include &lt;openssl/evp.h&gt;
 #include &lt;openssl/rsa.h&gt;
 EVP_PKEY_CTX *ctx;
 unsigned char *skey;
 size_t skeylen;
 EVP_PKEY *pkey, *peerkey;
 /* NB: assumes pkey, peerkey have been already set up */
 ctx = EVP_PKEY_CTX_new(pkey, NULL);
 if (!ctx)
     /* Error occurred */
 if (EVP_PKEY_derive_init(ctx) &lt;= 0)
     /* Error */
 if (EVP_PKEY_derive_set_peer(ctx, peerkey) &lt;= 0)
     /* Error */
 /* Determine buffer length */
 if (EVP_PKEY_derive(ctx, NULL, &amp;skeylen) &lt;= 0)
     /* Error */
 skey = OPENSSL_malloc(skeylen);
 if (!skey)
     /* malloc failure */
 if (EVP_PKEY_derive(ctx, skey, &amp;skeylen) &lt;= 0)
     /* Error */
 /* Shared secret is skey bytes written to buffer skey */
</pre> <h2>SEE ALSO</h2>
<p><b>EVP_PKEY_CTX_new</b>(3), <b>EVP_PKEY_encrypt</b>(3), <b>EVP_PKEY_decrypt</b>(3), <b>EVP_PKEY_sign</b>(3), <b>EVP_PKEY_verify</b>(3), <b>EVP_PKEY_verify_recover</b>(3), <b>EVP_KEYEXCH_fetch</b>(3)</p> <h2>HISTORY</h2>
<p>The <b>EVP_PKEY_derive_init()</b>, <b>EVP_PKEY_derive_set_peer()</b> and <b>EVP_PKEY_derive()</b> functions were originally added in OpenSSL 1.0.0.</p>
<p>The <b>EVP_PKEY_derive_init_ex()</b> and <b>EVP_PKEY_derive_set_peer_ex()</b> functions were added in OpenSSL 3.0.</p>
<p>The <b>EVP_PKEY_derive_SKEY()</b> function was added in OpenSSL 3.6.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2006-2025 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
