---
title: "EVP_PKEY_get_octet_string_param(3)"
name: "evp_pkey_get_octet_string_param"
section: "3"
letter: "e"
url: "/docs/linux/man/3-evp_pkey_get_octet_string_param/"
description: "EVP_PKEY_gettable_params, EVP_PKEY_get_params, EVP_PKEY_get_int_param, EVP_PKEY_get_size_t_param, EVP_PKEY_get_bn_param, EVP_PKEY_get_utf8_string_param, EVP_PKEY_get_octet_string_param – retrieve key parameters from a key"
---

<p>EVP_PKEY_gettable_params, EVP_PKEY_get_params, EVP_PKEY_get_int_param, EVP_PKEY_get_size_t_param, EVP_PKEY_get_bn_param, EVP_PKEY_get_utf8_string_param, EVP_PKEY_get_octet_string_param – retrieve key parameters from a key</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/evp.h&gt;
 const OSSL_PARAM *EVP_PKEY_gettable_params(EVP_PKEY *pkey);
 int EVP_PKEY_get_params(const EVP_PKEY *pkey, OSSL_PARAM params[]);
 int EVP_PKEY_get_int_param(const EVP_PKEY *pkey, const char *key_name,
                            int *out);
 int EVP_PKEY_get_size_t_param(const EVP_PKEY *pkey, const char *key_name,
                               size_t *out);
 int EVP_PKEY_get_bn_param(const EVP_PKEY *pkey, const char *key_name,
                           BIGNUM **bn);
 int EVP_PKEY_get_utf8_string_param(const EVP_PKEY *pkey, const char *key_name,
                                    char *str, size_t max_buf_sz,
                                    size_t *out_len);
 int EVP_PKEY_get_octet_string_param(const EVP_PKEY *pkey, const char *key_name,
                                     unsigned char *buf, size_t max_buf_sz,
                                     size_t *out_len);</code></pre><h2>DESCRIPTION</h2>
<p>See <b>OSSL_PARAM</b>(3) for information about parameters.</p>
<p><b>EVP_PKEY_get_params()</b> retrieves parameters from the key <i>pkey</i>, according to the contents of <i>params</i>.</p>
<p><b>EVP_PKEY_gettable_params()</b> returns a constant list of <i>params</i> indicating the names and types of key parameters that can be retrieved.</p>
<p>An <b>OSSL_PARAM</b>(3) of type <b>OSSL_PARAM_INTEGER</b> or <b>OSSL_PARAM_UNSIGNED_INTEGER</b> is of arbitrary length. Such a parameter can be obtained using any of the functions <b>EVP_PKEY_get_int_param()</b>, <b>EVP_PKEY_get_size_t_param()</b> or <b>EVP_PKEY_get_bn_param()</b>. Attempting to obtain an integer value that does not fit into a native C <b>int</b> type will cause <b>EVP_PKEY_get_int_param()</b> to fail. Similarly attempting to obtain an integer value that is negative or does not fit into a native C <b>size_t</b> type using <b>EVP_PKEY_get_size_t_param()</b> will also fail.</p>
<p><b>EVP_PKEY_get_int_param()</b> retrieves a key <i>pkey</i> integer value <i>*out</i> associated with a name of <i>key_name</i> if it fits into &quot;int&quot; type. For parameters that do not fit into &quot;int&quot; use <b>EVP_PKEY_get_bn_param()</b>.</p>
<p><b>EVP_PKEY_get_size_t_param()</b> retrieves a key <i>pkey</i> size_t value <i>*out</i> associated with a name of <i>key_name</i> if it fits into &quot;size_t&quot; type. For parameters that do not fit into &quot;size_t&quot; use <b>EVP_PKEY_get_bn_param()</b>.</p>
<p><b>EVP_PKEY_get_bn_param()</b> retrieves a key <i>pkey</i> BIGNUM value <i>**bn</i> associated with a name of <i>key_name</i>. If <i>*bn</i> is NULL then the BIGNUM is allocated by the method.</p>
<p><b>EVP_PKEY_get_utf8_string_param()</b> get a key <i>pkey</i> UTF8 string value into a buffer <i>str</i> of maximum size <i>max_buf_sz</i> associated with a name of <i>key_name</i>. The maximum size must be large enough to accommodate the string value including a terminating NUL byte, or this function will fail. If <i>out_len</i> is not NULL, <i>*out_len</i> is set to the length of the string not including the terminating NUL byte. The required buffer size not including the terminating NUL byte can be obtained from <i>*out_len</i> by calling the function with <i>str</i> set to NULL.</p>
<p><b>EVP_PKEY_get_octet_string_param()</b> get a key <i>pkey</i>'s octet string value into a buffer <i>buf</i> of maximum size <i>max_buf_sz</i> associated with a name of <i>key_name</i>. If <i>out_len</i> is not NULL, <i>*out_len</i> is set to the length of the contents. The required buffer size can be obtained from <i>*out_len</i> by calling the function with <i>buf</i> set to NULL.</p> <h2>NOTES</h2>
<p>These functions only work for <b>EVP_PKEY</b>s that contain a provider side key.</p> <h2>RETURN VALUES</h2>
<p><b>EVP_PKEY_gettable_params()</b> returns NULL on error or if it is not supported.</p>
<p>All other methods return 1 if a value associated with the key's <i>key_name</i> was successfully returned, or 0 if there was an error. An error may be returned by methods <b>EVP_PKEY_get_utf8_string_param()</b> and <b>EVP_PKEY_get_octet_string_param()</b> if <i>max_buf_sz</i> is not big enough to hold the value. If <i>out_len</i> is not NULL, <i>*out_len</i> will be assigned the required buffer size to hold the value.</p> <h2>EXAMPLES</h2>
<pre> #include &lt;openssl/evp.h&gt;
 char curve_name[64];
 unsigned char pub[256];
 BIGNUM *bn_priv = NULL;
 /*
  * NB: assumes 'key' is set up before the next step. In this example the key
  * is an EC key.
  */
 if (!EVP_PKEY_get_utf8_string_param(key, OSSL_PKEY_PARAM_GROUP_NAME,
                                     curve_name, sizeof(curve_name), &amp;len)) {
   /* Error */
 }
 if (!EVP_PKEY_get_octet_string_param(key, OSSL_PKEY_PARAM_PUB_KEY,
                                      pub, sizeof(pub), &amp;len)) {
     /* Error */
 }
 if (!EVP_PKEY_get_bn_param(key, OSSL_PKEY_PARAM_PRIV_KEY, &amp;bn_priv)) {
     /* Error */
 }
 BN_clear_free(bn_priv);
</pre> <h2>SEE ALSO</h2>
<p><b>EVP_PKEY_CTX_new</b>(3), <b>provider-keymgmt</b>(7), <b>OSSL_PARAM</b>(3)</p> <h2>HISTORY</h2>
<p>These functions were added in OpenSSL 3.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2020-2022 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
