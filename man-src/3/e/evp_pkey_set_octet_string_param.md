---
title: "EVP_PKEY_set_octet_string_param(3)"
name: "evp_pkey_set_octet_string_param"
section: "3"
letter: "e"
url: "/docs/linux/man/3-evp_pkey_set_octet_string_param/"
description: "EVP_PKEY_settable_params, EVP_PKEY_set_params, EVP_PKEY_set_int_param, EVP_PKEY_set_size_t_param, EVP_PKEY_set_bn_param, EVP_PKEY_set_utf8_string_param, EVP_PKEY_set_octet_string_param – set key parameters into a key"
---

<p>EVP_PKEY_settable_params, EVP_PKEY_set_params, EVP_PKEY_set_int_param, EVP_PKEY_set_size_t_param, EVP_PKEY_set_bn_param, EVP_PKEY_set_utf8_string_param, EVP_PKEY_set_octet_string_param – set key parameters into a key</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/evp.h&gt;
 const OSSL_PARAM *EVP_PKEY_settable_params(const EVP_PKEY *pkey);
 int EVP_PKEY_set_params(EVP_PKEY *pkey, OSSL_PARAM params[]);
 int EVP_PKEY_set_int_param(EVP_PKEY *pkey, const char *key_name, int in);
 int EVP_PKEY_set_size_t_param(EVP_PKEY *pkey, const char *key_name, size_t in);
 int EVP_PKEY_set_bn_param(EVP_PKEY *pkey, const char *key_name,
                           const BIGNUM *bn);
 int EVP_PKEY_set_utf8_string_param(EVP_PKEY *pkey, const char *key_name,
                                    const char *str);
 int EVP_PKEY_set_octet_string_param(EVP_PKEY *pkey, const char *key_name,
                                     const unsigned char *buf, size_t bsize);</code></pre><h2>DESCRIPTION</h2>
<p>These functions can be used to set additional parameters into an existing <b>EVP_PKEY</b>.</p>
<p><b>EVP_PKEY_set_params()</b> sets one or more <i>params</i> into a <i>pkey</i>. See <b>OSSL_PARAM</b>(3) for information about parameters.</p>
<p><b>EVP_PKEY_settable_params()</b> returns a constant list of <i>params</i> indicating the names and types of key parameters that can be set. See <b>OSSL_PARAM</b>(3) for information about parameters.</p>
<p><b>EVP_PKEY_set_int_param()</b> sets an integer value <i>in</i> into a key <i>pkey</i> for the associated field <i>key_name</i>.</p>
<p><b>EVP_PKEY_set_size_t_param()</b> sets an size_t value <i>in</i> into a key <i>pkey</i> for the associated field <i>key_name</i>.</p>
<p><b>EVP_PKEY_set_bn_param()</b> sets the BIGNUM value <i>bn</i> into a key <i>pkey</i> for the associated field <i>key_name</i>.</p>
<p><b>EVP_PKEY_set_utf8_string_param()</b> sets the UTF8 string <i>str</i> into a key <i>pkey</i> for the associated field <i>key_name</i>.</p>
<p><b>EVP_PKEY_set_octet_string_param()</b> sets the octet string value <i>buf</i> with a size <i>bsize</i> into a key <i>pkey</i> for the associated field <i>key_name</i>.</p> <h2>NOTES</h2>
<p>These functions only work for <b>EVP_PKEY</b>s that contain a provider side key.</p> <h2>RETURN VALUES</h2>
<p><b>EVP_PKEY_settable_params()</b> returns NULL on error or if it is not supported,</p>
<p>All other methods return 1 if a value was successfully set, or 0 if there was an error.</p> <h2>SEE ALSO</h2>
<p><b>EVP_PKEY_gettable_params</b>(3), <b>EVP_PKEY_CTX_new</b>(3), <b>provider-keymgmt</b>(7), <b>OSSL_PARAM</b>(3),</p> <h2>HISTORY</h2>
<p>These functions were added in OpenSSL 3.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2020-2021 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
