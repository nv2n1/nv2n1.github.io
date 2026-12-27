---
title: "CMAC_CTX_get0_cipher_ctx(3)"
name: "cmac_ctx_get0_cipher_ctx"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cmac_ctx_get0_cipher_ctx/"
description: "CMAC_CTX, CMAC_CTX_new, CMAC_CTX_cleanup, CMAC_CTX_free, CMAC_CTX_get0_cipher_ctx, CMAC_CTX_copy, CMAC_Init, CMAC_Update, CMAC_Final, CMAC_resume – create cipher-based message authentication codes"
---

<p>CMAC_CTX, CMAC_CTX_new, CMAC_CTX_cleanup, CMAC_CTX_free, CMAC_CTX_get0_cipher_ctx, CMAC_CTX_copy, CMAC_Init, CMAC_Update, CMAC_Final, CMAC_resume – create cipher-based message authentication codes</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/cmac.h&gt;</code></pre><p>The following functions have been deprecated since OpenSSL 3.0, and can be disabled entirely by defining OPENSSL_API_COMPAT with a suitable version value, see openssl_user_macros(7).</p><pre><code> typedef struct CMAC_CTX_st CMAC_CTX;
 CMAC_CTX *CMAC_CTX_new(void);
 void CMAC_CTX_cleanup(CMAC_CTX *ctx);
 void CMAC_CTX_free(CMAC_CTX *ctx);
 EVP_CIPHER_CTX *CMAC_CTX_get0_cipher_ctx(CMAC_CTX *ctx);
 int CMAC_CTX_copy(CMAC_CTX *out, const CMAC_CTX *in);
 int CMAC_Init(CMAC_CTX *ctx, const void *key, size_t keylen,
               const EVP_CIPHER *cipher, ENGINE *impl);
 int CMAC_Update(CMAC_CTX *ctx, const void *data, size_t dlen);
 int CMAC_Final(CMAC_CTX *ctx, unsigned char *out, size_t *poutlen);
 int CMAC_resume(CMAC_CTX *ctx);</code></pre><h2>DESCRIPTION</h2>
<p>The low-level MAC functions documented on this page are deprecated. Applications should use the new <b>EVP_MAC</b>(3) interface. Specifically, utilize the following functions for MAC operations:</p>
<dl> 
<dt><b>EVP_MAC_CTX_new</b>(3) to create a new MAC context.</dt> 
 
<dt><b>EVP_MAC_CTX_free</b>(3) to free the MAC context.</dt> 
 
<dt><b>EVP_MAC_init</b>(3) to initialize the MAC context.</dt> 
 
<dt><b>EVP_MAC_update</b>(3) to update the MAC with data.</dt> 
 
<dt><b>EVP_MAC_final</b>(3) to finalize the MAC and retrieve the output.</dt> 

</dl>
<p>Alternatively, for a single-step MAC computation, use the <b>EVP_Q_mac</b>(3) function.</p>
<p>The <b>CMAC_CTX</b> type is a structure used for the provision of CMAC (Cipher-based Message Authentication Code) operations.</p>
<p><b>CMAC_CTX_new()</b> creates a new <b>CMAC_CTX</b> structure and returns a pointer to it.</p>
<p><b>CMAC_CTX_cleanup()</b> resets the <b>CMAC_CTX</b> structure, clearing any internal data but not freeing the structure itself.</p>
<p><b>CMAC_CTX_free()</b> frees the <b>CMAC_CTX</b> structure and any associated resources. If the argument is NULL, no action is taken.</p>
<p><b>CMAC_CTX_get0_cipher_ctx()</b> returns a pointer to the internal <b>EVP_CIPHER_CTX</b> structure within the <b>CMAC_CTX</b>.</p>
<p><b>CMAC_CTX_copy()</b> copies the state from one <b>CMAC_CTX</b> structure to another.</p>
<p><b>CMAC_Init()</b> initializes the <b>CMAC_CTX</b> structure for a new CMAC calculation with the specified key, key length, and cipher type. <i>impl</i> <b>must</b> be NULL.</p>
<p><b>CMAC_Update()</b> processes data to be included in the CMAC calculation. This function can be called multiple times to update the context with additional data.</p>
<p><b>CMAC_Final()</b> finalizes the CMAC calculation and retrieves the resulting MAC value. The output is stored in the provided buffer, and the length is stored in the variable pointed to by <i>poutlen</i>. To determine the required buffer size, call with <i>out</i> set to NULL, which stores only the length in <i>poutlen</i>. Allocate a buffer of this size and call <b>CMAC_Final()</b> again with the allocated buffer to retrieve the MAC.</p>
<p><b>CMAC_resume()</b> resumes a previously finalized CMAC calculation, allowing additional data to be processed and a new MAC to be generated.</p> <h2>RETURN VALUES</h2>
<p><b>CMAC_CTX_new()</b> returns a pointer to a new <b>CMAC_CTX</b> structure or NULL if an error occurs.</p>
<p><b>CMAC_CTX_get0_cipher_ctx()</b> returns a pointer to the internal <b>EVP_CIPHER_CTX</b> structure, or NULL if an error occurs.</p>
<p><b>CMAC_CTX_copy()</b>, <b>CMAC_Init()</b>, <b>CMAC_Update()</b>, <b>CMAC_Final()</b> and <b>CMAC_resume()</b> return 1 for success or 0 if an error occurs.</p> <h2>HISTORY</h2>
<p>All functions described here were deprecated in OpenSSL 3.0. For replacements, see <b>EVP_MAC_CTX_new</b>(3), <b>EVP_MAC_CTX_free</b>(3), <b>EVP_MAC_init</b>(3), <b>EVP_MAC_update</b>(3), and <b>EVP_MAC_final</b>(3).</p> <h2>COPYRIGHT</h2>
<p>Copyright 2024 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
