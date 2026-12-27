---
title: "OSSL_ENCODER_CTX_set_pem_password_cb(3)"
name: "ossl_encoder_ctx_set_pem_password_cb"
section: "3"
letter: "o"
url: "/docs/linux/man/3-ossl_encoder_ctx_set_pem_password_cb/"
description: "OSSL_ENCODER_CTX_new_for_pkey, OSSL_ENCODER_CTX_set_cipher, OSSL_ENCODER_CTX_set_passphrase, OSSL_ENCODER_CTX_set_pem_password_cb, OSSL_ENCODER_CTX_set_passphrase_cb, OSSL_ENCODER_CTX_set_passphrase_ui – Encoder routines to encode EVP_PKEYs"
---

<p>OSSL_ENCODER_CTX_new_for_pkey, OSSL_ENCODER_CTX_set_cipher, OSSL_ENCODER_CTX_set_passphrase, OSSL_ENCODER_CTX_set_pem_password_cb, OSSL_ENCODER_CTX_set_passphrase_cb, OSSL_ENCODER_CTX_set_passphrase_ui - Encoder routines to encode EVP_PKEYs</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/encoder.h&gt;
 OSSL_ENCODER_CTX *
 OSSL_ENCODER_CTX_new_for_pkey(const EVP_PKEY *pkey, int selection,
                               const char *output_type,
                               const char *output_structure,
                               const char *propquery);
 int OSSL_ENCODER_CTX_set_cipher(OSSL_ENCODER_CTX *ctx,
                                 const char *cipher_name,
                                 const char *propquery);
 int OSSL_ENCODER_CTX_set_passphrase(OSSL_ENCODER_CTX *ctx,
                                     const unsigned char *kstr,
                                     size_t klen);
 int OSSL_ENCODER_CTX_set_pem_password_cb(OSSL_ENCODER_CTX *ctx,
                                          pem_password_cb *cb, void *cbarg);
 int OSSL_ENCODER_CTX_set_passphrase_ui(OSSL_ENCODER_CTX *ctx,
                                        const UI_METHOD *ui_method,
                                        void *ui_data);
 int OSSL_ENCODER_CTX_set_passphrase_cb(OSSL_ENCODER_CTX *ctx,
                                        OSSL_PASSPHRASE_CALLBACK *cb,
                                        void *cbarg);</code></pre><h2>DESCRIPTION</h2>
<p><b>OSSL_ENCODER_CTX_new_for_pkey()</b> is a utility function that creates a <b>OSSL_ENCODER_CTX</b>, finds all applicable encoder implementations and sets them up, so almost all the caller has to do next is call functions like <b>OSSL_ENCODER_to_bio</b>(3). <i>output_type</i> determines the final output encoding, and <i>selection</i> can be used to select what parts of the <i>pkey</i> should be included in the output. <i>output_type</i> is further discussed in &quot;Output types&quot; below, and <i>selection</i> is further described in &quot;Selections&quot;.</p>
<p>Internally, <b>OSSL_ENCODER_CTX_new_for_pkey()</b> uses the names from the <b>EVP_KEYMGMT</b>(3) implementation associated with <i>pkey</i> to build a list of applicable encoder implementations that are used to process the <i>pkey</i> into the encoding named by <i>output_type</i>, with the outermost structure named by <i>output_structure</i> if that's relevant. All these implementations are implicitly fetched, with <i>propquery</i> for finer selection.</p>
<p>If no suitable encoder implementation is found, <b>OSSL_ENCODER_CTX_new_for_pkey()</b> still creates a <b>OSSL_ENCODER_CTX</b>, but with no associated encoder (<b>OSSL_ENCODER_CTX_get_num_encoders</b>(3) returns zero). This helps the caller to distinguish between an error when creating the <b>OSSL_ENCODER_CTX</b> and missing encoder implementation, and allows it to act accordingly.</p>
<p>Note that <b>OSSL_ENCODER_CTX_new_for_pkey()</b> freezes some fields of the OSSL_ENCODER_CTX, and as a result the functions <b>OSSL_ENCODER_CTX_add_encoder</b>(3), <b>OSSL_ENCODER_CTX_add_extra</b>(3), <b>OSSL_ENCODER_CTX_set_cleanup</b>(3), <b>OSSL_ENCODER_CTX_set_construct</b>(3), <b>OSSL_ENCODER_CTX_set_construct_data</b>(3), <b>OSSL_ENCODER_CTX_set_output_structure</b>(3), <b>OSSL_ENCODER_CTX_set_output_type</b>(3) and <b>OSSL_ENCODER_CTX_set_selection</b>(3) return an error if called on the resulting context. Note that <b>OSSL_ENCODER_CTX_set_params</b>(3) remains available to set encoder parameters.</p>
<p><b>OSSL_ENCODER_CTX_set_cipher()</b> tells the implementation what cipher should be used to encrypt encoded keys. The cipher is given by name <i>cipher_name</i>. The interpretation of that <i>cipher_name</i> is implementation dependent. The implementation may implement the cipher directly itself or by other implementations, or it may choose to fetch it. If the implementation supports fetching the cipher, then it may use <i>propquery</i> as properties to be queried for when fetching. <i>cipher_name</i> may also be NULL, which will result in unencrypted encoding.</p>
<p><b>OSSL_ENCODER_CTX_set_passphrase()</b> gives the implementation a pass phrase to use when encrypting the encoded private key. Alternatively, a pass phrase callback may be specified with the following functions.</p>
<p><b>OSSL_ENCODER_CTX_set_pem_password_cb()</b>, <b>OSSL_ENCODER_CTX_set_passphrase_ui()</b> and <b>OSSL_ENCODER_CTX_set_passphrase_cb()</b> sets up a callback method that the implementation can use to prompt for a pass phrase, giving the caller the choice of preferred pass phrase callback form. These are called indirectly, through an internal <b>OSSL_PASSPHRASE_CALLBACK</b>(3) function.</p> <h3>Output types</h3>
<p>The possible <b>EVP_PKEY</b> output types depends on the available implementations.</p>
<p>OpenSSL has built in implementations for the following output types:</p>
<dl> 
<dt>&quot;TEXT&quot;</dt> 
<dd>The output is a human readable description of the key. <b>EVP_PKEY_print_private</b>(3), <b>EVP_PKEY_print_public</b>(3) and <b>EVP_PKEY_print_params</b>(3) use this for their output.</dd> 
<dt>&quot;DER&quot;</dt> 
<dd>The output is the DER encoding of the <i>selection</i> of the <i>pkey</i>.</dd> 
<dt>&quot;PEM&quot;</dt> 
<dd>The output is the <i>selection</i> of the <i>pkey</i> in PEM format.</dd>
</dl> <h3>Selections</h3>
<p><i>selection</i> can be any one of the values described in &quot;Selections&quot; in <b>EVP_PKEY_fromdata</b>(3).</p>
<p>These are only 'hints' since the encoder implementations are free to determine what makes sense to include in the output, and this may depend on the desired output. For example, an EC key in a PKCS#8 structure doesn't usually include the public key.</p> <h2>RETURN VALUES</h2>
<p><b>OSSL_ENCODER_CTX_new_for_pkey()</b> returns a pointer to an <b>OSSL_ENCODER_CTX</b>, or NULL if it couldn't be created.</p>
<p><b>OSSL_ENCODER_CTX_set_cipher()</b>, <b>OSSL_ENCODER_CTX_set_passphrase()</b>, <b>OSSL_ENCODER_CTX_set_pem_password_cb()</b>, <b>OSSL_ENCODER_CTX_set_passphrase_ui()</b> and <b>OSSL_ENCODER_CTX_set_passphrase_cb()</b> all return 1 on success, or 0 on failure.</p> <h2>SEE ALSO</h2>
<p><b>provider</b>(7), <b>OSSL_ENCODER</b>(3), <b>OSSL_ENCODER_CTX</b>(3), <b>OSSL_ENCODER_CTX_set_params</b>(3).</p> <h2>HISTORY</h2>
<p>The functions described here were added in OpenSSL 3.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2019-2022 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
