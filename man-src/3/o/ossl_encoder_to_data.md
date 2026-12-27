---
title: "OSSL_ENCODER_to_data(3)"
name: "ossl_encoder_to_data"
section: "3"
letter: "o"
url: "/docs/linux/man/3-ossl_encoder_to_data/"
description: "OSSL_ENCODER_to_data, OSSL_ENCODER_to_bio, OSSL_ENCODER_to_fp – Routines to perform an encoding"
---

<p>OSSL_ENCODER_to_data, OSSL_ENCODER_to_bio, OSSL_ENCODER_to_fp – Routines to perform an encoding</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/encoder.h&gt;
 int OSSL_ENCODER_to_data(OSSL_ENCODER_CTX *ctx, unsigned char **pdata,
                          size_t *pdata_len);
 int OSSL_ENCODER_to_bio(OSSL_ENCODER_CTX *ctx, BIO *out);
 int OSSL_ENCODER_to_fp(OSSL_ENCODER_CTX *ctx, FILE *fp);</code></pre><p>Feature availability macros:</p><dl> 
<dt><b>OSSL_ENCODER_to_fp()</b> is only available when <b>OPENSSL_NO_STDIO</b> is undefined.</dt> 

</dl><h2>DESCRIPTION</h2>
<p><b>OSSL_ENCODER_to_data()</b> runs the encoding process for the context <i>ctx</i>, with the output going to the <i>*pdata</i> and <i>*pdata_len</i>. If <i>*pdata</i> is NULL when <b>OSSL_ENCODER_to_data()</b> is called, a buffer will be allocated using <b>OPENSSL_zalloc</b>(3), and <i>*pdata</i> will be set to point at the start of that buffer, and <i>*pdata_len</i> will be assigned its length when <b>OSSL_ENCODER_to_data()</b> returns. If <i>*pdata</i> is non-NULL when <b>OSSL_ENCODER_to_data()</b> is called, <i>*pdata_len</i> is assumed to have its size. In this case, <i>*pdata</i> will be set to point after the encoded bytes, and <i>*pdata_len</i> will be assigned the number of remaining bytes.</p>
<p><b>OSSL_ENCODER_to_bio()</b> runs the encoding process for the context <i>ctx</i>, with the output going to the <b>BIO</b> <i>out</i>.</p>
<p><b>OSSL_ENCODER_to_fp()</b> does the same thing as <b>OSSL_ENCODER_to_bio()</b>, except that the output is going to the <b>FILE</b> <i>fp</i>.</p>
<p>For <b>OSSL_ENCODER_to_bio()</b> and <b>OSSL_ENCODER_to_fp()</b>, the application is required to set up the <b>BIO</b> or <b>FILE</b> properly, for example to have it in text or binary mode as is appropriate for the encoder output type.</p> <h2>RETURN VALUES</h2>
<p><b>OSSL_ENCODER_to_bio()</b>, <b>OSSL_ENCODER_to_fp()</b> and <b>OSSL_ENCODER_to_data()</b> return 1 on success, or 0 on failure.</p> <h2>EXAMPLES</h2>
<p>To encode a pkey as PKCS#8 with PEM format into a bio:</p>

<pre> OSSL_ENCODER_CTX *ectx;
 const char *format = &quot;PEM&quot;;
 const char *structure = &quot;PrivateKeyInfo&quot;; /* PKCS#8 structure */
 const unsigned char *pass = &quot;my password&quot;;
 ectx = OSSL_ENCODER_CTX_new_for_pkey(pkey,
                                      OSSL_KEYMGMT_SELECT_KEYPAIR
                                      | OSSL_KEYMGMT_SELECT_DOMAIN_PARAMETERS,
                                      format, structure,
                                      NULL);
 if (ectx == NULL) {
     /* error: no suitable potential encoders found */
 }
 if (pass != NULL)
     OSSL_ENCODER_CTX_set_passphrase(ectx, pass, strlen(pass));
 if (OSSL_ENCODER_to_bio(ectx, bio)) {
     /* pkey was successfully encoded into the bio */
 } else {
     /* encoding failure */
 }
 OSSL_ENCODER_CTX_free(ectx);
</pre>
<p>To encode a pkey as PKCS#8 with DER format encrypted with AES-256-CBC into a buffer:</p>

<pre> OSSL_ENCODER_CTX *ectx;
 const char *format = &quot;DER&quot;;
 const char *structure = &quot;PrivateKeyInfo&quot;; /* PKCS#8 structure */
 const unsigned char *pass = &quot;my password&quot;;
 unsigned char *data = NULL;
 size_t datalen;
 ectx = OSSL_ENCODER_CTX_new_for_pkey(pkey,
                                      OSSL_KEYMGMT_SELECT_KEYPAIR
                                      | OSSL_KEYMGMT_SELECT_DOMAIN_PARAMETERS,
                                      format, structure,
                                      NULL);
 if (ectx == NULL) {
     /* error: no suitable potential encoders found */
 }
 if (pass != NULL) {
     OSSL_ENCODER_CTX_set_passphrase(ectx, pass, strlen(pass));
     OSSL_ENCODER_CTX_set_cipher(ctx, &quot;AES-256-CBC&quot;, NULL);
 }
 if (OSSL_ENCODER_to_data(ectx, &amp;data, &amp;datalen)) {
     /*
      * pkey was successfully encoded into a newly allocated
      * data buffer
      */
 } else {
     /* encoding failure */
 }
 OSSL_ENCODER_CTX_free(ectx);
</pre> <h2>SEE ALSO</h2>
<p><b>provider</b>(7), <b>OSSL_ENCODER_CTX</b>(3)</p> <h2>HISTORY</h2>
<p>The functions described here were added in OpenSSL 3.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2019-2021 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
