---
title: "OSSL_DECODER_CTX_set_pem_password_cb(3)"
name: "ossl_decoder_ctx_set_pem_password_cb"
section: "3"
letter: "o"
url: "/docs/linux/man/3-ossl_decoder_ctx_set_pem_password_cb/"
description: "OSSL_DECODER_CTX_new_for_pkey, OSSL_DECODER_CTX_set_passphrase, OSSL_DECODER_CTX_set_pem_password_cb, OSSL_DECODER_CTX_set_passphrase_ui, OSSL_DECODER_CTX_set_passphrase_cb – Decoder routines to decode EVP_PKEYs"
---

<p>OSSL_DECODER_CTX_new_for_pkey, OSSL_DECODER_CTX_set_passphrase, OSSL_DECODER_CTX_set_pem_password_cb, OSSL_DECODER_CTX_set_passphrase_ui, OSSL_DECODER_CTX_set_passphrase_cb – Decoder routines to decode EVP_PKEYs</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/decoder.h&gt;
 OSSL_DECODER_CTX *
 OSSL_DECODER_CTX_new_for_pkey(EVP_PKEY **pkey,
                               const char *input_type,
                               const char *input_struct,
                               const char *keytype, int selection,
                               OSSL_LIB_CTX *libctx, const char *propquery);
 int OSSL_DECODER_CTX_set_passphrase(OSSL_DECODER_CTX *ctx,
                                     const unsigned char *kstr,
                                     size_t klen);
 int OSSL_DECODER_CTX_set_pem_password_cb(OSSL_DECODER_CTX *ctx,
                                          pem_password_cb *cb,
                                          void *cbarg);
 int OSSL_DECODER_CTX_set_passphrase_ui(OSSL_DECODER_CTX *ctx,
                                        const UI_METHOD *ui_method,
                                        void *ui_data);
 int OSSL_DECODER_CTX_set_passphrase_cb(OSSL_DECODER_CTX *ctx,
                                        OSSL_PASSPHRASE_CALLBACK *cb,
                                        void *cbarg);</code></pre><h2>DESCRIPTION</h2>
<p><b>OSSL_DECODER_CTX_new_for_pkey()</b> is a utility function that creates a <b>OSSL_DECODER_CTX</b>, finds all applicable decoder implementations and sets them up, so all the caller has to do next is call functions like <b>OSSL_DECODER_from_bio</b>(3). The caller may use the optional <i>input_type</i>, <i>input_struct</i>, <i>keytype</i> and <i>selection</i> to specify what the input is expected to contain. The <i>pkey</i> must reference an <b>EVP_PKEY *</b> variable that will be set to the newly created <b>EVP_PKEY</b> on successful decoding. The referenced variable must be initialized to NULL before calling the function.</p>
<p>Internally <b>OSSL_DECODER_CTX_new_for_pkey()</b> searches for all available <b>EVP_KEYMGMT</b>(3) implementations, and then builds a list of all potential decoder implementations that may be able to process the encoded input into data suitable for <b>EVP_PKEY</b>s. All these implementations are implicitly fetched using <i>libctx</i> and <i>propquery</i>.</p>
<p>The search of decoder implementations can be limited with <i>input_type</i> and <i>input_struct</i> which specifies a starting input type and input structure. NULL is valid for both of them and signifies that the decoder implementations will find out the input type on their own. They are set with <b>OSSL_DECODER_CTX_set_input_type</b>(3) and <b>OSSL_DECODER_CTX_set_input_structure</b>(3). See &quot;Input Types&quot; and &quot;Input Structures&quot; below for further information.</p>
<p>The search of decoder implementations can also be limited with <i>keytype</i> and <i>selection</i>, which specifies the expected resulting keytype and contents. NULL and zero are valid and signify that the decoder implementations will find out the keytype and key contents on their own from the input they get.</p>
<p>If no suitable decoder implementation is found, <b>OSSL_DECODER_CTX_new_for_pkey()</b> still creates a <b>OSSL_DECODER_CTX</b>, but with no associated decoder (<b>OSSL_DECODER_CTX_get_num_decoders</b>(3) returns zero). This helps the caller to distinguish between an error when creating the <b>OSSL_DECODER_CTX</b> and missing decoder implementation, and allows it to act accordingly.</p>
<p>and <b>OSSL_DECODER_CTX_set_selection()</b>,</p>
<p>Note that <b>OSSL_DECODER_CTX_new_for_pkey()</b> freezes some fields of the OSSL_DECODER_CTX, and as a result the functions <b>OSSL_DECODER_CTX_add_decoder</b>(3), <b>OSSL_DECODER_CTX_add_extra</b>(3), <b>OSSL_DECODER_CTX_set_cleanup</b>(3), <b>OSSL_DECODER_CTX_set_construct</b>(3), <b>OSSL_DECODER_CTX_set_construct_data</b>(3), <b>OSSL_DECODER_CTX_set_input_structure</b>(3), <b>OSSL_DECODER_CTX_set_input_type</b>(3) and <b>OSSL_DECODER_CTX_set_selection</b>(3) return an error if called on the resulting context. Note that <b>OSSL_DECODER_CTX_set_params</b>(3) remains available to set decoder parameters.</p>
<p><b>OSSL_DECODER_CTX_set_passphrase()</b> gives the implementation a pass phrase to use when decrypting the encoded private key. Alternatively, a pass phrase callback may be specified with the following functions.</p>
<p><b>OSSL_DECODER_CTX_set_pem_password_cb()</b>, <b>OSSL_DECODER_CTX_set_passphrase_ui()</b> and <b>OSSL_DECODER_CTX_set_passphrase_cb()</b> set up a callback method that the implementation can use to prompt for a pass phrase, giving the caller the choice of preferred pass phrase callback form. These are called indirectly, through an internal <b>OSSL_PASSPHRASE_CALLBACK</b>(3) function.</p>
<p>The internal <b>OSSL_PASSPHRASE_CALLBACK</b>(3) function caches the pass phrase, to be reused in all decodings that are performed in the same decoding run (for example, within one <b>OSSL_DECODER_from_bio</b>(3) call).</p> <h3>Input Types</h3>
<p>Available input types depend on the implementations that available providers offer, and provider documentation should have the details.</p>
<p>Among the known input types that OpenSSL decoder implementations offer for <b>EVP_PKEY</b>s are &quot;DER&quot;, &quot;PEM&quot;, &quot;MSBLOB&quot; and &quot;PVK&quot;. See <b>openssl-glossary</b>(7) for further information on what these input types mean.</p> <h3>Input Structures</h3>
<p>Available input structures depend on the implementations that available providers offer, and provider documentation should have the details.</p>
<p>Among the known input structures that OpenSSL decoder implementations offer for <b>EVP_PKEY</b>s are &quot;pkcs8&quot; and &quot;SubjectPublicKeyInfo&quot;.</p>
<p>OpenSSL decoder implementations also support the input structure &quot;type-specific&quot;. This is the structure used for keys encoded according to key type specific specifications. For example, RSA keys encoded according to PKCS#1.</p> <h3>Selections</h3>
<p><i>selection</i> can be any one of the values described in &quot;Selections&quot; in <b>EVP_PKEY_fromdata</b>(3). Additionally <i>selection</i> can also be set to <b>0</b> to indicate that the code will auto detect the selection.</p> <h2>RETURN VALUES</h2>
<p><b>OSSL_DECODER_CTX_new_for_pkey()</b> returns a pointer to a <b>OSSL_DECODER_CTX</b>, or NULL if it couldn't be created.</p>
<p><b>OSSL_DECODER_CTX_set_passphrase()</b>, <b>OSSL_DECODER_CTX_set_pem_password_cb()</b>, <b>OSSL_DECODER_CTX_set_passphrase_ui()</b> and <b>OSSL_DECODER_CTX_set_passphrase_cb()</b> all return 1 on success, or 0 on failure.</p> <h2>SEE ALSO</h2>
<p><b>provider</b>(7), <b>OSSL_DECODER</b>(3), <b>OSSL_DECODER_CTX</b>(3), <b>OSSL_DECODER_CTX_set_params</b>(3).</p> <h2>HISTORY</h2>
<p>The functions described here were added in OpenSSL 3.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2020-2024 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
