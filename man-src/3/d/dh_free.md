---
title: "dh_free(3)"
name: "dh_free"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dh_free/"
description: "DH_new, DH_free – allocate and free DH objects"
---

<p>DH_new, DH_free – allocate and free DH objects</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/dh.h&gt;</code></pre><p>The following functions have been deprecated since OpenSSL 3.0, and can be hidden entirely by defining OPENSSL_API_COMPAT with a suitable version value, see openssl_user_macros(7):</p><pre><code> DH* DH_new(void);
 void DH_free(DH *dh);</code></pre><h2>DESCRIPTION</h2>
<p><b>DH_new()</b> allocates and initializes a <b>DH</b> structure.</p>
<p><b>DH_free()</b> frees the <b>DH</b> structure and its components. The values are erased before the memory is returned to the system. If <b>dh</b> is NULL nothing is done.</p> <h2>RETURN VALUES</h2>
<p>If the allocation fails, <b>DH_new()</b> returns <b>NULL</b> and sets an error code that can be obtained by <b>ERR_get_error</b>(3). Otherwise it returns a pointer to the newly allocated structure.</p>
<p><b>DH_free()</b> returns no value.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-dh_new/">DH_new</a></b>(3), <b>ERR_get_error</b>(3), <b>DH_generate_parameters</b>(3), <b><a href="/docs/linux/man/3-dh_generate_key/">DH_generate_key</a></b>(3), <b>EVP_PKEY-DH</b>(7)</p> <h2>HISTORY</h2>
<p>All of these functions were deprecated in OpenSSL 3.0.</p>
<p>For replacement see <b>EVP_PKEY-DH</b>(7).</p> <h2>COPYRIGHT</h2>
<p>Copyright 2000-2016 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
