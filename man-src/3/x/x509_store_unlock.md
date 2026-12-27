---
title: "X509_STORE_unlock(3)"
name: "x509_store_unlock"
section: "3"
letter: "x"
url: "/docs/linux/man/3-x509_store_unlock/"
description: "X509_STORE_new, X509_STORE_up_ref, X509_STORE_free, X509_STORE_lock,X509_STORE_unlock – X509_STORE allocation, freeing and locking functions"
---

<p>X509_STORE_new, X509_STORE_up_ref, X509_STORE_free, X509_STORE_lock,X509_STORE_unlock – X509_STORE allocation, freeing and locking functions</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/x509_vfy.h&gt;
 X509_STORE *X509_STORE_new(void);
 void X509_STORE_free(X509_STORE *xs);
 int X509_STORE_lock(X509_STORE *xs);
 int X509_STORE_unlock(X509_STORE *xs);
 int X509_STORE_up_ref(X509_STORE *xs);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>X509_STORE_new()</b> function returns a new X509_STORE.</p>
<p><b>X509_STORE_up_ref()</b> increments the reference count associated with the X509_STORE object.</p>
<p><b>X509_STORE_lock()</b> locks the store from reads and writes by other threads, and <b>X509_STORE_unlock()</b> unlocks it. Not all operations require locking the store, see the notes on thread safety below.</p>
<p><b>X509_STORE_free()</b> decrements the reference count of the X509_STORE object. The store's memory is only freed when its reference count drops to zero. If the argument is NULL, nothing is done.</p> <h2>NOTES</h2> <h3>Thread Safety</h3>
<p>When an <b>X509_STORE</b> is shared across multiple threads, each thread or component that holds a pointer to it should call <b>X509_STORE_up_ref()</b> to acquire a reference, and release the reference with <b>X509_STORE_free()</b> when done.</p>
<p>Adding certificates or CRLs, for example <b>X509_STORE_add_cert</b>(3) or <b>X509_STORE_add_crl</b>(3), as well as looking up objects from the cache with <b>X509_STORE_CTX_get_by_subject</b>(3) are safe to call concurrently from multiple threads on the same store without external synchronization, provided the ownership to the X509_STORE is obtained by acquiring a reference in advance.</p>
<p>Store <i>configuration</i> functions (<b>X509_STORE_set_flags()</b>, <b>X509_STORE_set_depth()</b>, <b>X509_STORE_set_purpose()</b>, <b>X509_STORE_set_trust()</b>, and similar) are <b>not</b> safe to call concurrently with any other operation on the same store; the store must be fully configured before being shared with other threads.</p>
<p>One useful pattern is having a single owner thread that calls <b>X509_STORE_free()</b> only after joining with all threads that use the store.</p> <h2>RETURN VALUES</h2>
<p><b>X509_STORE_new()</b> returns a newly created X509_STORE or NULL if the call fails.</p>
<p><b>X509_STORE_up_ref()</b>, <b>X509_STORE_lock()</b> and <b>X509_STORE_unlock()</b> return 1 for success and 0 for failure.</p>
<p><b>X509_STORE_free()</b> does not return values.</p> <h2>SEE ALSO</h2>
<p><b>X509_STORE_set_verify_cb_func</b>(3) <b>X509_STORE_get0_param</b>(3)</p> <h2>HISTORY</h2>
<p>The <b>X509_STORE_up_ref()</b>, <b>X509_STORE_lock()</b> and <b>X509_STORE_unlock()</b> functions were added in OpenSSL 1.1.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2016-2026 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
