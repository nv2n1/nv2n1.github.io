---
title: "HMAC_CTX_set_flags(3)"
name: "hmac_ctx_set_flags"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hmac_ctx_set_flags/"
description: "HMAC, HMAC_CTX_new, HMAC_CTX_reset, HMAC_CTX_free, HMAC_Init, HMAC_Init_ex, HMAC_Update, HMAC_Final, HMAC_CTX_copy, HMAC_CTX_set_flags, HMAC_CTX_get_md, HMAC_size – HMAC message authentication code"
---

<p>HMAC, HMAC_CTX_new, HMAC_CTX_reset, HMAC_CTX_free, HMAC_Init, HMAC_Init_ex, HMAC_Update, HMAC_Final, HMAC_CTX_copy, HMAC_CTX_set_flags, HMAC_CTX_get_md, HMAC_size – HMAC message authentication code</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/hmac.h&gt;
 unsigned char *HMAC(const EVP_MD *evp_md, const void *key, int key_len,
                     const unsigned char *data, size_t data_len,
                     unsigned char *md, unsigned int *md_len);</code></pre><p>The following functions have been deprecated since OpenSSL 3.0, and can be hidden entirely by defining OPENSSL_API_COMPAT with a suitable version value, see openssl_user_macros(7):</p><pre><code> HMAC_CTX *HMAC_CTX_new(void);
 int HMAC_CTX_reset(HMAC_CTX *ctx);
 int HMAC_Init_ex(HMAC_CTX *ctx, const void *key, int key_len,
                  const EVP_MD *md, ENGINE *impl);
 int HMAC_Update(HMAC_CTX *ctx, const unsigned char *data, size_t len);
 int HMAC_Final(HMAC_CTX *ctx, unsigned char *md, unsigned int *len);
 void HMAC_CTX_free(HMAC_CTX *ctx);
 int HMAC_CTX_copy(HMAC_CTX *dctx, HMAC_CTX *sctx);
 void HMAC_CTX_set_flags(HMAC_CTX *ctx, unsigned long flags);
 const EVP_MD *HMAC_CTX_get_md(const HMAC_CTX *ctx);
 size_t HMAC_size(const HMAC_CTX *e);</code></pre><p>The following function has been deprecated since OpenSSL 1.1.0, and can be hidden entirely by defining OPENSSL_API_COMPAT with a suitable version value, see openssl_user_macros(7):</p><pre><code> int HMAC_Init(HMAC_CTX *ctx, const void *key, int key_len,
               const EVP_MD *md);</code></pre><h2>DESCRIPTION</h2>
<p>HMAC is a MAC (message authentication code), i.e. a keyed hash function used for message authentication, which is based on a hash function.</p>
<p><b>HMAC()</b> computes the message authentication code of the <i>data_len</i> bytes at <i>data</i> using the hash function <i>evp_md</i> and the key <i>key</i> which is <i>key_len</i> bytes long. The <i>key</i> may also be NULL with <i>key_len</i> being 0.</p>
<p>It places the result in <i>md</i> (which must have space for the output of the hash function, which is no more than <b>EVP_MAX_MD_SIZE</b> bytes). If <i>md</i> is NULL, the digest is placed in a static array. The size of the output is placed in <i>md_len</i>, unless it is NULL. Note: passing a NULL value for <i>md</i> to use the static array is not thread safe.</p>
<p><i>evp_md</i> is a message digest such as <b>EVP_sha1()</b>, <b>EVP_ripemd160()</b> etc. HMAC does not support variable output length digests such as <b>EVP_shake128()</b> and <b>EVP_shake256()</b>.</p>
<p><b>HMAC()</b> uses the default <b>OSSL_LIB_CTX</b>. Use <b>EVP_Q_mac</b>(3) instead if a library context is required.</p>
<p>All of the functions described below are deprecated. Applications should instead use <b>EVP_MAC_CTX_new</b>(3), <b>EVP_MAC_CTX_free</b>(3), <b>EVP_MAC_init</b>(3), <b>EVP_MAC_update</b>(3) and <b>EVP_MAC_final</b>(3) or the 'quick' single-shot MAC function <b>EVP_Q_mac</b>(3).</p>
<p><b>HMAC_CTX_new()</b> creates a new HMAC_CTX in heap memory.</p>
<p><b>HMAC_CTX_reset()</b> clears an existing <b>HMAC_CTX</b> and associated resources, making it suitable for new computations as if it was newly created with <b>HMAC_CTX_new()</b>.</p>
<p><b>HMAC_CTX_free()</b> erases the key and other data from the <b>HMAC_CTX</b>, releases any associated resources and finally frees the <b>HMAC_CTX</b> itself. If the argument is NULL, nothing is done.</p>
<p>The following functions may be used if the message is not completely stored in memory:</p>
<p><b>HMAC_Init_ex()</b> initializes or reuses a <b>HMAC_CTX</b> structure to use the hash function <i>evp_md</i> and key <i>key</i>. If both are NULL, or if <i>key</i> is NULL and <i>evp_md</i> is the same as the previous call, then the existing key is reused. <i>ctx</i> must have been created with <b>HMAC_CTX_new()</b> before the first use of an <b>HMAC_CTX</b> in this function. <i>impl</i> <b>must</b> be NULL.</p>
<p>If <b>HMAC_Init_ex()</b> is called with <i>key</i> NULL and <i>evp_md</i> is not the same as the previous digest used by <i>ctx</i> then an error is returned because reuse of an existing key with a different digest is not supported.</p>
<p><b>HMAC_Init()</b> initializes a <b>HMAC_CTX</b> structure to use the hash function <i>evp_md</i> and the key <i>key</i> which is <i>key_len</i> bytes long.</p>
<p><b>HMAC_Update()</b> can be called repeatedly with chunks of the message to be authenticated (<i>len</i> bytes at <i>data</i>).</p>
<p><b>HMAC_Final()</b> places the message authentication code in <i>md</i>, which must have space for the hash function output.</p>
<p><b>HMAC_CTX_copy()</b> copies all of the internal state from <i>sctx</i> into <i>dctx</i>.</p>
<p><b>HMAC_CTX_set_flags()</b> applies the specified flags to the internal EVP_MD_CTXs. These flags have the same meaning as for <b>EVP_MD_CTX_set_flags</b>(3).</p>
<p><b>HMAC_CTX_get_md()</b> returns the EVP_MD that has previously been set for the supplied HMAC_CTX.</p>
<p><b>HMAC_size()</b> returns the length in bytes of the underlying hash function output.</p> <h2>RETURN VALUES</h2>
<p><b>HMAC()</b> returns a pointer to the message authentication code or NULL if an error occurred.</p>
<p><b>HMAC_CTX_new()</b> returns a pointer to a new <b>HMAC_CTX</b> on success or NULL if an error occurred.</p>
<p><b>HMAC_CTX_reset()</b>, <b>HMAC_Init_ex()</b>, <b>HMAC_Update()</b>, <b>HMAC_Final()</b> and <b>HMAC_CTX_copy()</b> return 1 for success or 0 if an error occurred.</p>
<p><b>HMAC_CTX_get_md()</b> return the EVP_MD previously set for the supplied HMAC_CTX or NULL if no EVP_MD has been set.</p>
<p><b>HMAC_size()</b> returns the length in bytes of the underlying hash function output or zero on error.</p> <h2>CONFORMING TO</h2>
<p>RFC 2104</p> <h2>SEE ALSO</h2>
<p><b>SHA1</b>(3), <b>EVP_Q_mac</b>(3), <b>evp</b>(7)</p> <h2>HISTORY</h2>
<p>All functions except for <b>HMAC()</b> were deprecated in OpenSSL 3.0.</p>
<p><b>HMAC_CTX_init()</b> was replaced with <b>HMAC_CTX_reset()</b> in OpenSSL 1.1.0.</p>
<p><b>HMAC_CTX_cleanup()</b> existed in OpenSSL before version 1.1.0.</p>
<p><b>HMAC_CTX_new()</b>, <b>HMAC_CTX_free()</b> and <b>HMAC_CTX_get_md()</b> are new in OpenSSL 1.1.0.</p>
<p><b>HMAC_Init_ex()</b>, <b>HMAC_Update()</b> and <b>HMAC_Final()</b> did not return values in OpenSSL before version 1.0.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2000-2024 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
