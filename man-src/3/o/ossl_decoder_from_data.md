---
title: "OSSL_DECODER_from_data(3)"
name: "ossl_decoder_from_data"
section: "3"
letter: "o"
url: "/docs/linux/man/3-ossl_decoder_from_data/"
description: "OSSL_DECODER_from_data, OSSL_DECODER_from_bio, OSSL_DECODER_from_fp – Routines to perform a decoding"
---

<p>OSSL_DECODER_from_data, OSSL_DECODER_from_bio, OSSL_DECODER_from_fp – Routines to perform a decoding</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/decoder.h&gt;
 int OSSL_DECODER_from_bio(OSSL_DECODER_CTX *ctx, BIO *in);
 int OSSL_DECODER_from_fp(OSSL_DECODER_CTX *ctx, FILE *fp);
 int OSSL_DECODER_from_data(OSSL_DECODER_CTX *ctx, const unsigned char **pdata,
                            size_t *pdata_len);</code></pre><p>Feature availability macros:</p><dl> 
<dt><b>OSSL_DECODER_from_fp()</b> is only available when <b>OPENSSL_NO_STDIO</b> is undefined.</dt> 

</dl><h2>DESCRIPTION</h2>
<p><b>OSSL_DECODER_from_data()</b> runs the decoding process for the context <i>ctx</i>, with input coming from <i>*pdata</i>, <i>*pdata_len</i> bytes long. Both <i>*pdata</i> and <i>*pdata_len</i> must be non-NULL. When <b>OSSL_DECODER_from_data()</b> returns, <i>*pdata</i> is updated to point at the location after what has been decoded, and <i>*pdata_len</i> to have the number of remaining bytes.</p>
<p><b>OSSL_DECODER_from_bio()</b> runs the decoding process for the context <i>ctx</i>, with the input coming from the <b>BIO</b> <i>in</i>. Should it make a difference, it's recommended to have the BIO set in binary mode rather than text mode.</p>
<p><b>OSSL_DECODER_from_fp()</b> does the same thing as <b>OSSL_DECODER_from_bio()</b>, except that the input is coming from the <b>FILE</b> <i>fp</i>.</p> <h2>RETURN VALUES</h2>
<p><b>OSSL_DECODER_from_bio()</b>, <b>OSSL_DECODER_from_data()</b> and <b>OSSL_DECODER_from_fp()</b> return 1 on success, or 0 on failure.</p> <h2>EXAMPLES</h2>
<p>To decode an RSA key encoded with PEM from a bio:</p>

<pre> OSSL_DECODER_CTX *dctx;
 EVP_PKEY *pkey = NULL;
 const char *format = &quot;PEM&quot;;   /* NULL for any format */
 const char *structure = NULL; /* any structure */
 const char *keytype = &quot;RSA&quot;;  /* NULL for any key */
 const unsigned char *pass = &quot;my password&quot;;
 dctx = OSSL_DECODER_CTX_new_for_pkey(&amp;pkey, format, structure,
                                      keytype,
                                      OSSL_KEYMGMT_SELECT_KEYPAIR,
                                      NULL, NULL);
 if (dctx == NULL) {
     /* error: no suitable potential decoders found */
 }
 if (pass != NULL)
     OSSL_DECODER_CTX_set_passphrase(dctx, pass, strlen(pass));
 if (OSSL_DECODER_from_bio(dctx, bio)) {
     /* pkey is created with the decoded data from the bio */
 } else {
     /* decoding failure */
 }
 OSSL_DECODER_CTX_free(dctx);
</pre>
<p>To decode an EC key encoded with DER from a buffer:</p>

<pre> OSSL_DECODER_CTX *dctx;
 EVP_PKEY *pkey = NULL;
 const char *format = &quot;DER&quot;;   /* NULL for any format */
 const char *structure = NULL; /* any structure */
 const char *keytype = &quot;EC&quot;;   /* NULL for any key */
 const unsigned char *pass = NULL
 const unsigned char *data = buffer;
 size_t datalen = sizeof(buffer);
 dctx = OSSL_DECODER_CTX_new_for_pkey(&amp;pkey, format, structure,
                                      keytype,
                                      OSSL_KEYMGMT_SELECT_KEYPAIR
                                      | OSSL_KEYMGMT_SELECT_DOMAIN_PARAMETERS,
                                      NULL, NULL);
 if (dctx == NULL) {
     /* error: no suitable potential decoders found */
 }
 if (pass != NULL)
     OSSL_DECODER_CTX_set_passphrase(dctx, pass, strlen(pass));
 if (OSSL_DECODER_from_data(dctx, &amp;data, &amp;datalen)) {
     /* pkey is created with the decoded data from the buffer */
 } else {
     /* decoding failure */
 }
 OSSL_DECODER_CTX_free(dctx);
</pre> <h2>SEE ALSO</h2>
<p><b>provider</b>(7), <b>OSSL_DECODER_CTX</b>(3)</p> <h2>HISTORY</h2>
<p>The functions described here were added in OpenSSL 3.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2020-2023 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
