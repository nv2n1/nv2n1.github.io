---
title: "DSA_free(3)"
name: "dsa_free"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dsa_free/"
description: "DSA_new, DSA_free – allocate and free DSA objects"
---

<p>DSA_new, DSA_free – allocate and free DSA objects</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/dsa.h&gt;</code></pre><p>The following functions have been deprecated since OpenSSL 3.0, and can be hidden entirely by defining OPENSSL_API_COMPAT with a suitable version value, see openssl_user_macros(7):</p><pre><code> DSA* DSA_new(void);
 void DSA_free(DSA *dsa);</code></pre><h2>DESCRIPTION</h2>
<p>All of the functions described on this page are deprecated. Applications should instead use <b>EVP_PKEY_new</b>(3) and <b>EVP_PKEY_free</b>(3).</p>
<p><b>DSA_new()</b> allocates and initializes a <b>DSA</b> structure. It is equivalent to calling DSA_new_method(NULL).</p>
<p><b>DSA_free()</b> frees the <b>DSA</b> structure and its components. The values are erased before the memory is returned to the system. If <b>dsa</b> is NULL nothing is done.</p> <h2>RETURN VALUES</h2>
<p>If the allocation fails, <b>DSA_new()</b> returns <b>NULL</b> and sets an error code that can be obtained by <b>ERR_get_error</b>(3). Otherwise it returns a pointer to the newly allocated structure.</p>
<p><b>DSA_free()</b> returns no value.</p> <h2>SEE ALSO</h2>
<p><b>EVP_PKEY_new</b>(3), <b>EVP_PKEY_free</b>(3), <b>DSA_new</b>(3), <b>ERR_get_error</b>(3), <b>DSA_generate_parameters</b>(3), <b>DSA_generate_key</b>(3)</p> <h2>HISTORY</h2>
<p>All of these functions were deprecated in OpenSSL 3.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2000-2016 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
