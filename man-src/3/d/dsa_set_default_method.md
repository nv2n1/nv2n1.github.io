---
title: "DSA_set_default_method(3)"
name: "dsa_set_default_method"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dsa_set_default_method/"
description: "DSA_set_default_method, DSA_get_default_method, DSA_set_method, DSA_new_method, DSA_OpenSSL – select DSA method"
---

<p>DSA_set_default_method, DSA_get_default_method, DSA_set_method, DSA_new_method, DSA_OpenSSL – select DSA method</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/dsa.h&gt;</code></pre><p>The following functions have been deprecated since OpenSSL 3.0, and can be hidden entirely by defining OPENSSL_API_COMPAT with a suitable version value, see openssl_user_macros(7):</p><pre><code> void DSA_set_default_method(const DSA_METHOD *meth);
 const DSA_METHOD *DSA_get_default_method(void);
 int DSA_set_method(DSA *dsa, const DSA_METHOD *meth);
 DSA *DSA_new_method(ENGINE *engine);
 const DSA_METHOD *DSA_OpenSSL(void);</code></pre><h2>DESCRIPTION</h2>
<p>All of the functions described on this page are deprecated. Applications should providers instead of method overrides.</p>
<p>A <b>DSA_METHOD</b> specifies the functions that OpenSSL uses for DSA operations. By modifying the method, alternative implementations such as hardware accelerators may be used.</p>
<p>Initially, the default DSA_METHOD is the OpenSSL internal implementation, as returned by <b>DSA_OpenSSL()</b>.</p>
<p><b>DSA_set_default_method()</b> makes <b>meth</b> the default method for all DSA structures created later. <b>NB</b>: This function is not thread-safe and should not be called at the same time as other OpenSSL functions.</p>
<p><b>DSA_get_default_method()</b> returns a pointer to the current default DSA_METHOD.</p>
<p><b>DSA_set_method()</b> selects <b>meth</b> to perform all operations using the key <b>dsa</b>. This will replace the DSA_METHOD used by the DSA key. It is possible to have DSA keys that only work with certain DSA_METHOD implementations, and in such cases attempting to change the DSA_METHOD for the key can have unexpected results. See <b>DSA_meth_new</b>(3) for information on constructing custom DSA_METHOD objects.</p>
<p><b>DSA_new_method()</b> allocates and initializes a DSA structure so that the DSA_METHOD controlled by <b>DSA_set_default_method()</b> is used. <i>engine</i> <b>must</b> be NULL.</p> <h2>RETURN VALUES</h2>
<p><b>DSA_OpenSSL()</b> and <b>DSA_get_default_method()</b> return pointers to the respective <b>DSA_METHOD</b>s.</p>
<p><b>DSA_set_default_method()</b> returns no value.</p>
<p><b>DSA_set_method()</b> returns nonzero if the provided <b>meth</b> was successfully set as the method for <b>dsa</b>.</p>
<p><b>DSA_new_method()</b> returns NULL and sets an error code that can be obtained by <b>ERR_get_error</b>(3) if the allocation fails. Otherwise it returns a pointer to the newly allocated structure.</p> <h2>SEE ALSO</h2>
<p><b>DSA_new</b>(3), <b>DSA_new</b>(3), <b>DSA_meth_new</b>(3)</p> <h2>HISTORY</h2>
<p>All of these functions were deprecated in OpenSSL 3.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2000-2025 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
