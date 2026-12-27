---
title: "DSA_dup_DH(3)"
name: "dsa_dup_dh"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dsa_dup_dh/"
description: "DSA_dup_DH – create a DH structure out of DSA structure"
---

<p>DSA_dup_DH – create a DH structure out of DSA structure</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/dsa.h&gt;</code></pre><p>The following functions have been deprecated since OpenSSL 3.0, and can be hidden entirely by defining OPENSSL_API_COMPAT with a suitable version value, see openssl_user_macros(7):</p><pre><code> DH *DSA_dup_DH(const DSA *r);</code></pre><h2>DESCRIPTION</h2>
<p>The function described on this page is deprecated. There is no direct replacement, applications should use the EVP_PKEY APIs for Diffie-Hellman operations.</p>
<p><b>DSA_dup_DH()</b> duplicates DSA parameters/keys as DH parameters/keys. q is lost during that conversion, but the resulting DH parameters contain its length.</p> <h2>RETURN VALUES</h2>
<p><b>DSA_dup_DH()</b> returns the new <b>DH</b> structure, and NULL on error. The error codes can be obtained by <b>ERR_get_error</b>(3).</p> <h2>NOTE</h2>
<p>Be careful to avoid small subgroup attacks when using this.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-dh_new/">DH_new</a></b>(3), <b>DSA_new</b>(3), <b>ERR_get_error</b>(3)</p> <h2>HISTORY</h2>
<p>This function was deprecated in OpenSSL 3.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2000-2020 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
