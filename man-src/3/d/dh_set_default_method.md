---
title: "dh_set_default_method(3)"
name: "dh_set_default_method"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dh_set_default_method/"
description: "DH_set_default_method, DH_get_default_method, DH_set_method, DH_new_method, DH_OpenSSL – select DH method"
---

<p>DH_set_default_method, DH_get_default_method, DH_set_method, DH_new_method, DH_OpenSSL – select DH method</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/dh.h&gt;</code></pre><p>The following functions have been deprecated since OpenSSL 3.0, and can be hidden entirely by defining OPENSSL_API_COMPAT with a suitable version value, see openssl_user_macros(7):</p><pre><code> void DH_set_default_method(const DH_METHOD *meth);
 const DH_METHOD *DH_get_default_method(void);
 int DH_set_method(DH *dh, const DH_METHOD *meth);
 DH *DH_new_method(ENGINE *engine);
 const DH_METHOD *DH_OpenSSL(void);</code></pre><h2>DESCRIPTION</h2>
<p>All of the functions described on this page are deprecated. Applications should instead use the provider APIs.</p>
<p>A <b>DH_METHOD</b> specifies the functions that OpenSSL uses for Diffie-Hellman operations. By modifying the method, alternative implementations such as hardware accelerators may be used.</p>
<p>Initially, the default DH_METHOD is the OpenSSL internal implementation, as returned by <b>DH_OpenSSL()</b>.</p>
<p><b>DH_set_default_method()</b> makes <b>meth</b> the default method for all DH structures created later. <b>NB</b>: This function is not thread-safe and should not be called at the same time as other OpenSSL functions.</p>
<p><b>DH_get_default_method()</b> returns a pointer to the current default DH_METHOD.</p>
<p><b>DH_set_method()</b> selects <b>meth</b> to perform all operations using the key <b>dh</b>. This will replace the DH_METHOD used by the DH key. It is possible to have DH keys that only work with certain DH_METHOD implementations, and in such cases attempting to change the DH_METHOD for the key can have unexpected results. See <b>DH_meth_new</b>(3) for information on constructing custom DH_METHOD objects.</p>
<p><b>DH_new_method()</b> allocates and initializes a DH structure. <b>engine</b> must be NULL and the DH_METHOD controlled by <b>DH_set_default_method()</b> is used.</p>
<p>A new DH_METHOD object may be constructed using <b>DH_meth_new()</b> (see <b>DH_meth_new</b>(3)).</p> <h2>RETURN VALUES</h2>
<p><b>DH_OpenSSL()</b> and <b>DH_get_default_method()</b> return pointers to the respective <b>DH_METHOD</b>s.</p>
<p><b>DH_set_default_method()</b> returns no value.</p>
<p><b>DH_set_method()</b> returns nonzero if the provided <b>meth</b> was successfully set as the method for <b>dh</b>.</p>
<p><b>DH_new_method()</b> returns NULL and sets an error code that can be obtained by <b>ERR_get_error</b>(3) if the allocation fails. Otherwise it returns a pointer to the newly allocated structure.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-dh_new/">DH_new</a></b>(3), <b><a href="/docs/linux/man/3-dh_new/">DH_new</a></b>(3), <b>DH_meth_new</b>(3)</p> <h2>HISTORY</h2>
<p>All of these functions were deprecated in OpenSSL 3.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2000-2025 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
