---
title: "EVP_PKEY_CTX_get_keygen_info(3)"
name: "evp_pkey_ctx_get_keygen_info"
section: "3"
letter: "e"
url: "/docs/linux/man/3-evp_pkey_ctx_get_keygen_info/"
description: "EVP_PKEY_Q_keygen, EVP_PKEY_keygen_init, EVP_PKEY_paramgen_init, EVP_PKEY_generate, EVP_PKEY_CTX_set_cb, EVP_PKEY_CTX_get_cb, EVP_PKEY_CTX_get_keygen_info, EVP_PKEY_CTX_set_app_data, EVP_PKEY_CTX_get_app_data, EVP_PKEY_gen_cb, EVP_PKEY_paramgen, EVP_PKEY_keygen – key and parameter generation and check functions"
---

<p>EVP_PKEY_Q_keygen, EVP_PKEY_keygen_init, EVP_PKEY_paramgen_init, EVP_PKEY_generate, EVP_PKEY_CTX_set_cb, EVP_PKEY_CTX_get_cb, EVP_PKEY_CTX_get_keygen_info, EVP_PKEY_CTX_set_app_data, EVP_PKEY_CTX_get_app_data, EVP_PKEY_gen_cb, EVP_PKEY_paramgen, EVP_PKEY_keygen - key and parameter generation and check functions</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/evp.h&gt;
 EVP_PKEY *EVP_PKEY_Q_keygen(OSSL_LIB_CTX *libctx, const char *propq,
                             const char *type, ...);
 int EVP_PKEY_keygen_init(EVP_PKEY_CTX *ctx);
 int EVP_PKEY_paramgen_init(EVP_PKEY_CTX *ctx);
 int EVP_PKEY_generate(EVP_PKEY_CTX *ctx, EVP_PKEY **ppkey);
 int EVP_PKEY_paramgen(EVP_PKEY_CTX *ctx, EVP_PKEY **ppkey);
 int EVP_PKEY_keygen(EVP_PKEY_CTX *ctx, EVP_PKEY **ppkey);
 typedef int EVP_PKEY_gen_cb(EVP_PKEY_CTX *ctx);
 void EVP_PKEY_CTX_set_cb(EVP_PKEY_CTX *ctx, EVP_PKEY_gen_cb *cb);
 EVP_PKEY_gen_cb *EVP_PKEY_CTX_get_cb(EVP_PKEY_CTX *ctx);
 int EVP_PKEY_CTX_get_keygen_info(EVP_PKEY_CTX *ctx, int idx);
 void EVP_PKEY_CTX_set_app_data(EVP_PKEY_CTX *ctx, void *data);
 void *EVP_PKEY_CTX_get_app_data(EVP_PKEY_CTX *ctx);</code></pre><h2>DESCRIPTION</h2>
<p>Generating keys is sometimes straight forward, just generate the key's numbers and be done with it. However, there are certain key types that need key parameters, often called domain parameters but not necessarily limited to that, that also need to be generated. In addition to this, the caller may want to set user provided generation parameters that further affect key parameter or key generation, such as the desired key size.</p>
<p>To flexibly allow all that's just been described, key parameter and key generation is divided into an initialization of a key algorithm context, functions to set user provided parameters, and finally the key parameter or key generation function itself.</p>
<p>The key algorithm context must be created using <b>EVP_PKEY_CTX_new</b>(3) or variants thereof, see that manual for details.</p>
<p><b>EVP_PKEY_keygen_init()</b> initializes a public key algorithm context <i>ctx</i> for a key generation operation.</p>
<p><b>EVP_PKEY_paramgen_init()</b> is similar to <b>EVP_PKEY_keygen_init()</b> except key parameters are generated.</p>
<p>After initialization, generation parameters may be provided with <b>EVP_PKEY_CTX_ctrl</b>(3) or <b>EVP_PKEY_CTX_set_params</b>(3), or any other function described in those manuals.</p>
<p><b>EVP_PKEY_generate()</b> performs the generation operation, the resulting key parameters or key are written to <i>*ppkey</i>. If <i>*ppkey</i> is NULL when this function is called, it will be allocated, and should be freed by the caller when no longer useful, using <b>EVP_PKEY_free</b>(3).</p>
<p>When a key is generated, <b>EVP_PKEY_generate()</b> does not associate it with <i>ctx</i> or change <i>ctx</i> into a context for operations using that key. To use the generated key, create a new context with <b>EVP_PKEY_CTX_new_from_pkey</b>(3), passing <i>*ppkey</i>. The generation context can be reused for further generation operations or freed.</p>
<p><b>EVP_PKEY_paramgen()</b> and <b>EVP_PKEY_keygen()</b> do exactly the same thing as <b>EVP_PKEY_generate()</b>, after checking that the corresponding <b>EVP_PKEY_paramgen_init()</b> or <b>EVP_PKEY_keygen_init()</b> was used to initialize <i>ctx</i>. These are older functions that are kept for backward compatibility. It is safe to use <b>EVP_PKEY_generate()</b> instead.</p>
<p>The function <b>EVP_PKEY_set_cb()</b> sets the key or parameter generation callback to <i>cb</i>. The function <b>EVP_PKEY_CTX_get_cb()</b> returns the key or parameter generation callback.</p>
<p>The function <b>EVP_PKEY_CTX_get_keygen_info()</b> returns parameters associated with the generation operation. If <i>idx</i> is -1 the total number of parameters available is returned. Any non negative value returns the value of that parameter. <b>EVP_PKEY_CTX_gen_keygen_info()</b> with a nonnegative value for <i>idx</i> should only be called within the generation callback.</p>
<p>If the callback returns 0 then the key generation operation is aborted and an error occurs. This might occur during a time consuming operation where a user clicks on a &quot;cancel&quot; button.</p>
<p>The functions <b>EVP_PKEY_CTX_set_app_data()</b> and <b>EVP_PKEY_CTX_get_app_data()</b> associate an opaque, application-defined pointer with an EVP_PKEY_CTX object.</p>
<p>This pointer is not interpreted by the library and is reserved entirely for use by the application. It may be used to store arbitrary context or state that needs to be accessible wherever the corresponding EVP_PKEY_CTX is available.</p>
<p><b>EVP_PKEY_Q_keygen()</b> abstracts from the explicit use of <b>EVP_PKEY_CTX</b> while providing a 'quick' but limited way of generating a new asymmetric key pair. It provides shorthands for simple and common cases of key generation. As usual, the library context <i>libctx</i> and property query <i>propq</i> can be given for fetching algorithms from providers. If <i>type</i> is &quot;RSA&quot;, a <b>size_t</b> parameter must be given to specify the size of the RSA key. If <i>type</i> is &quot;EC&quot;, a string parameter must be given to specify the name of the EC curve. The list of built-in curves can be obtained programmatically using <b>EC_get_builtin_curves</b>(3), and their names can be retrieved using <b>OSSL_EC_curve_nid2name</b>(3). If <i>type</i> is: &quot;ED25519&quot;, &quot;ED448&quot;, &quot;SM2&quot;, &quot;X25519&quot;, &quot;X448&quot;, &quot;ML-DSA-44&quot;, &quot;ML-DSA-65&quot;, &quot;ML-DSA-87&quot;, &quot;ML-KEM-512&quot;, &quot;ML-KEM-768&quot;, or &quot;ML-KEM-1024&quot; no further parameters are needed. Other key types may be possible if they are supplied by the loaded providers. <b>EVP_PKEY_Q_keygen()</b> may be usable with such key types as long as they do not require further parameters.</p> <h2>RETURN VALUES</h2>
<p><b>EVP_PKEY_keygen_init()</b>, <b>EVP_PKEY_paramgen_init()</b>, <b>EVP_PKEY_keygen()</b> and <b>EVP_PKEY_paramgen()</b> return 1 for success and 0 or a negative value for failure. In particular a return value of -2 indicates the operation is not supported by the public key algorithm.</p>
<p><b>EVP_PKEY_Q_keygen()</b> returns an <b>EVP_PKEY</b>, or NULL on failure.</p> <h2>NOTES</h2>
<p>After the call to <b>EVP_PKEY_keygen_init()</b> or <b>EVP_PKEY_paramgen_init()</b> algorithm specific control operations can be performed to set any appropriate parameters for the operation.</p>
<p>The functions <b>EVP_PKEY_keygen()</b> and <b>EVP_PKEY_paramgen()</b> can be called more than once on the same context if several operations are performed using the same parameters.</p>
<p>The meaning of the parameters passed to the callback will depend on the algorithm and the specific implementation of the algorithm. Some might not give any useful information at all during key or parameter generation. Others might not even call the callback.</p>
<p>The operation performed by key or parameter generation depends on the algorithm used. In some cases (e.g. EC with a supplied named curve) the &quot;generation&quot; option merely sets the appropriate fields in an EVP_PKEY structure.</p>
<p>In OpenSSL an EVP_PKEY structure containing a private key also contains the public key components and parameters (if any). An OpenSSL private key is equivalent to what some libraries call a &quot;key pair&quot;. A private key can be used in functions which require the use of a public key or parameters.</p> <h2>EXAMPLES</h2>
<p>Generate a 2048 bit RSA key, then initialize a context for encryption:</p>

<pre> #include &lt;openssl/evp.h&gt;
 #include &lt;openssl/rsa.h&gt;
 EVP_PKEY_CTX *ctx;
 EVP_PKEY *pkey = NULL;
 ctx = EVP_PKEY_CTX_new_from_name(NULL, &quot;RSA&quot;, NULL);
 if (!ctx)
     /* Error occurred */
 if (EVP_PKEY_keygen_init(ctx) &lt;= 0)
     /* Error */
 if (EVP_PKEY_CTX_set_rsa_keygen_bits(ctx, 2048) &lt;= 0)
     /* Error */
 /* Generate key */
 if (EVP_PKEY_generate(ctx, &amp;pkey) &lt;= 0)
     /* Error */
 /* ctx is still a generation context; pkey contains the generated key */
 EVP_PKEY_CTX_free(ctx);
 ctx = EVP_PKEY_CTX_new_from_pkey(NULL, pkey, NULL);
 if (!ctx)
     /* Error occurred */
 if (EVP_PKEY_encrypt_init(ctx) &lt;= 0)
     /* Error */
</pre>
<p>Generate a key from a set of parameters:</p>

<pre> #include &lt;openssl/evp.h&gt;
 #include &lt;openssl/rsa.h&gt;
 EVP_PKEY_CTX *ctx;
 EVP_PKEY *pkey = NULL, *param;
 /* Assumed param is set up already */
 ctx = EVP_PKEY_CTX_new(param, NULL);
 if (!ctx)
     /* Error occurred */
 if (EVP_PKEY_keygen_init(ctx) &lt;= 0)
     /* Error */
 /* Generate key */
 if (EVP_PKEY_keygen(ctx, &amp;pkey) &lt;= 0)
     /* Error */
</pre>
<p>Example of generation callback for OpenSSL public key implementations:</p>

<pre> /* Application data is a BIO to output status to */
 EVP_PKEY_CTX_set_app_data(ctx, status_bio);
 static int genpkey_cb(EVP_PKEY_CTX *ctx)
 {
     char c = '*';
     BIO *b = EVP_PKEY_CTX_get_app_data(ctx);
     int p = EVP_PKEY_CTX_get_keygen_info(ctx, 0);
     if (p == 0)
         c = '.';
     if (p == 1)
         c = '+';
     if (p == 2)
         c = '*';
     if (p == 3)
         c = '\n';
     BIO_write(b, &amp;c, 1);
     (void)BIO_flush(b);
     return 1;
 }
</pre> <h2>SEE ALSO</h2>
<p><b>EVP_RSA_gen</b>(3), <b>EVP_EC_gen</b>(3), <b>EVP_PKEY_CTX_new</b>(3), <b>EVP_PKEY_encrypt</b>(3), <b>EVP_PKEY_decrypt</b>(3), <b>EVP_PKEY_sign</b>(3), <b>EVP_PKEY_verify</b>(3), <b>EVP_PKEY_verify_recover</b>(3), <b>EVP_PKEY_derive</b>(3)</p> <h2>HISTORY</h2>
<p><b>EVP_PKEY_keygen_init()</b>, int <b>EVP_PKEY_paramgen_init()</b>, <b>EVP_PKEY_keygen()</b>, <b>EVP_PKEY_paramgen()</b>, <b>EVP_PKEY_gen_cb()</b>, <b>EVP_PKEY_CTX_set_cb()</b>, <b>EVP_PKEY_CTX_get_cb()</b>, <b>EVP_PKEY_CTX_get_keygen_info()</b>, <b>EVP_PKEY_CTX_set_app_data()</b> and <b>EVP_PKEY_CTX_get_app_data()</b> were added in OpenSSL 1.0.0.</p>
<p><b>EVP_PKEY_Q_keygen()</b> and <b>EVP_PKEY_generate()</b> were added in OpenSSL 3.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2006-2026 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
