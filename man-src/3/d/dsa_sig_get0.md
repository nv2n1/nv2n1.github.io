---
title: "DSA_SIG_get0(3)"
name: "dsa_sig_get0"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dsa_sig_get0/"
description: "DSA_SIG_get0, DSA_SIG_set0, DSA_SIG_new, DSA_SIG_free – allocate and free DSA signature objects"
---

<p>DSA_SIG_get0, DSA_SIG_set0, DSA_SIG_new, DSA_SIG_free – allocate and free DSA signature objects</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/dsa.h&gt;
 DSA_SIG *DSA_SIG_new(void);
 void DSA_SIG_free(DSA_SIG *a);
 void DSA_SIG_get0(const DSA_SIG *sig, const BIGNUM **pr, const BIGNUM **ps);
 int DSA_SIG_set0(DSA_SIG *sig, BIGNUM *r, BIGNUM *s);</code></pre><h2>DESCRIPTION</h2>
<p><b>DSA_SIG_new()</b> allocates an empty <b>DSA_SIG</b> structure.</p>
<p><b>DSA_SIG_free()</b> frees the <b>DSA_SIG</b> structure and its components. The values are erased before the memory is returned to the system. If the argument is NULL, nothing is done.</p>
<p><b>DSA_SIG_get0()</b> returns internal pointers to the <b>r</b> and <b>s</b> values contained in <b>sig</b>.</p>
<p>The <b>r</b> and <b>s</b> values can be set by calling <b>DSA_SIG_set0()</b> and passing the new values for <b>r</b> and <b>s</b> as parameters to the function. Calling this function transfers the memory management of the values to the DSA_SIG object, and therefore the values that have been passed in should not be freed directly after this function has been called.</p> <h2>RETURN VALUES</h2>
<p>If the allocation fails, <b>DSA_SIG_new()</b> returns <b>NULL</b> and sets an error code that can be obtained by <b>ERR_get_error</b>(3). Otherwise it returns a pointer to the newly allocated structure.</p>
<p><b>DSA_SIG_free()</b> returns no value.</p>
<p><b>DSA_SIG_set0()</b> returns 1 on success or 0 on failure.</p> <h2>SEE ALSO</h2>
<p><b>EVP_PKEY_new</b>(3), <b>EVP_PKEY_free</b>(3), <b>EVP_PKEY_get_bn_param</b>(3), <b>ERR_get_error</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2000-2024 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
