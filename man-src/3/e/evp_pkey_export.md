---
title: "EVP_PKEY_export(3)"
name: "evp_pkey_export"
section: "3"
letter: "e"
url: "/docs/linux/man/3-evp_pkey_export/"
description: "EVP_PKEY_todata, EVP_PKEY_export – functions to return keys as an array of key parameters"
---

<p>EVP_PKEY_todata, EVP_PKEY_export – functions to return keys as an array of key parameters</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/evp.h&gt;
 int EVP_PKEY_todata(const EVP_PKEY *pkey, int selection, OSSL_PARAM **params);
 int EVP_PKEY_export(const EVP_PKEY *pkey, int selection,
                     OSSL_CALLBACK *export_cb, void *export_cbarg);</code></pre><h2>DESCRIPTION</h2>
<p>The functions described here are used to extract <b>EVP_PKEY</b> key values as an array of <b>OSSL_PARAM</b>(3).</p>
<p><b>EVP_PKEY_todata()</b> extracts values from a key <i>pkey</i> using the <i>selection</i>. <i>selection</i> is described in &quot;Selections&quot; in <b>EVP_PKEY_fromdata</b>(3). <b>OSSL_PARAM_free</b>(3) or <b>OSSL_PARAM_clear_free</b>(3) should be used to free the returned parameters in <i>*params</i>.</p>
<p><b>EVP_PKEY_export()</b> is similar to <b>EVP_PKEY_todata()</b> but uses a callback <i>export_cb</i> that gets passed the value of <i>export_cbarg</i>. See <b>openssl-core.h</b>(7) for more information about the callback. Note that the <b>OSSL_PARAM</b>(3) array that is passed to the callback is not persistent after the callback returns. The user must preserve the items of interest, or use <b>EVP_PKEY_todata()</b> if persistence is required.</p> <h2>NOTES</h2>
<p>These functions only work with key management methods coming from a provider. This is the mirror function to <b>EVP_PKEY_fromdata</b>(3).</p>
<p>LMS support is disabled by default at compile-time. To enable, specify the <b>enable-lms</b> build configuration option.</p> <h2>RETURN VALUES</h2>
<p><b>EVP_PKEY_todata()</b> and <b>EVP_PKEY_export()</b> return 1 for success and 0 for failure.</p> <h2>SEE ALSO</h2>
<p><b>OSSL_PARAM</b>(3), <b>openssl-core.h</b>(7), <b>EVP_PKEY_fromdata</b>(3), <b>EVP_PKEY-RSA</b>(7), <b>EVP_PKEY-EC</b>(7), <b>EVP_PKEY-DSA</b>(7), <b>EVP_PKEY-ED25519</b>(7) <b>EVP_PKEY-ED448</b>(7), <b>EVP_PKEY-DH</b>(7), <b>EVP_PKEY-X25519</b>(7), <b>EVP_PKEY-X448</b>(7), <b>EVP_PKEY-LMS</b>(7), <b>EVP_PKEY-ML-DSA</b>(7), <b>EVP_PKEY-ML-KEM</b>(7), <b>EVP_PKEY-SLH-DSA</b>(7).</p> <h2>HISTORY</h2>
<p>These functions were added in OpenSSL 3.0.</p>
<p>Support for <b>ML-DSA</b>, <b>ML-KEM</b> and <b>SLH-DSA</b> was added in OpenSSL 3.5.</p>
<p>Support for <b>LMS</b> was added in OpenSSL 3.6.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2021-2026 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
