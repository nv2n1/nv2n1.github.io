---
title: "rsa_free(3)"
name: "rsa_free"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rsa_free/"
description: "RSA_new, RSA_free – allocate and free RSA objects"
---

<p>RSA_new, RSA_free – allocate and free RSA objects</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/rsa.h&gt;</code></pre><p>The following functions have been deprecated since OpenSSL 3.0, and can be hidden entirely by defining OPENSSL_API_COMPAT with a suitable version value, see openssl_user_macros(7):</p><pre><code> RSA *RSA_new(void);
 void RSA_free(RSA *rsa);</code></pre><h2>DESCRIPTION</h2>
<p><b>RSA_new()</b> allocates and initializes an <b>RSA</b> structure. It is equivalent to calling RSA_new_method(NULL).</p>
<p><b>RSA_free()</b> frees the <b>RSA</b> structure and its components. The key is erased before the memory is returned to the system. If <b>rsa</b> is NULL nothing is done.</p> <h2>RETURN VALUES</h2>
<p>If the allocation fails, <b>RSA_new()</b> returns <b>NULL</b> and sets an error code that can be obtained by <b>ERR_get_error</b>(3). Otherwise it returns a pointer to the newly allocated structure.</p>
<p><b>RSA_free()</b> returns no value.</p> <h2>SEE ALSO</h2>
<p><b>ERR_get_error</b>(3), <b>RSA_generate_key</b>(3), <b><a href="/docs/linux/man/3-rsa_new_method/">RSA_new_method</a></b>(3)</p> <h2>HISTORY</h2>
<p>All functions described here were deprecated in OpenSSL 3.0. For replacement see <b>EVP_PKEY-RSA</b>(7).</p> <h2>COPYRIGHT</h2>
<p>Copyright 2000-2021 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
