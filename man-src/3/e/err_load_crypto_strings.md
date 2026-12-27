---
title: "ERR_load_crypto_strings(3)"
name: "err_load_crypto_strings"
section: "3"
letter: "e"
url: "/docs/linux/man/3-err_load_crypto_strings/"
description: "ERR_load_crypto_strings, SSL_load_error_strings, ERR_free_strings – load and free error strings"
---

<p>ERR_load_crypto_strings, SSL_load_error_strings, ERR_free_strings – load and free error strings</p> <h2>SYNOPSIS</h2>
<p>The following functions have been deprecated since OpenSSL 1.1.0, and can be hidden entirely by defining OPENSSL_API_COMPAT with a suitable version value, see openssl_user_macros(7):</p><pre><code> #include &lt;openssl/err.h&gt;
 void ERR_load_crypto_strings(void);
 void ERR_free_strings(void);
 #include &lt;openssl/ssl.h&gt;
 void SSL_load_error_strings(void);</code></pre><h2>DESCRIPTION</h2>
<p><b>ERR_load_crypto_strings()</b> registers the error strings for all <b>libcrypto</b> functions. <b>SSL_load_error_strings()</b> does the same, but also registers the <b>libssl</b> error strings.</p>
<p>In versions prior to OpenSSL 1.1.0, <b>ERR_free_strings()</b> releases any resources created by the above functions.</p> <h2>RETURN VALUES</h2>
<p><b>ERR_load_crypto_strings()</b>, <b>SSL_load_error_strings()</b> and <b>ERR_free_strings()</b> return no values.</p> <h2>SEE ALSO</h2>
<p><b>ERR_error_string</b>(3)</p> <h2>HISTORY</h2>
<p>The <b>ERR_load_crypto_strings()</b>, <b>SSL_load_error_strings()</b>, and <b>ERR_free_strings()</b> functions were deprecated in OpenSSL 1.1.0 by <b>OPENSSL_init_crypto()</b> and <b>OPENSSL_init_ssl()</b> and should not be used.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2000-2017 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
