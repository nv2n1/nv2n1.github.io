---
title: "SSL_SESSION_up_ref(3)"
name: "ssl_session_up_ref"
section: "3"
letter: "s"
url: "/docs/linux/man/3-ssl_session_up_ref/"
description: "SSL_SESSION_new, SSL_SESSION_dup, SSL_SESSION_up_ref, SSL_SESSION_free – create, free and manage SSL_SESSION structures"
---

<p>SSL_SESSION_new, SSL_SESSION_dup, SSL_SESSION_up_ref, SSL_SESSION_free – create, free and manage SSL_SESSION structures</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 SSL_SESSION *SSL_SESSION_new(void);
 SSL_SESSION *SSL_SESSION_dup(const SSL_SESSION *src);
 int SSL_SESSION_up_ref(SSL_SESSION *ses);
 void SSL_SESSION_free(SSL_SESSION *session);</code></pre><h2>DESCRIPTION</h2>
<p><b>SSL_SESSION_new()</b> creates a new SSL_SESSION structure and returns a pointer to it.</p>
<p><b>SSL_SESSION_dup()</b> creates a new SSL_SESSION structure that is a copy of <b>src</b>. The copy is not owned by any cache that <b>src</b> may have been in.</p>
<p><b>SSL_SESSION_up_ref()</b> increments the reference count on the given SSL_SESSION structure.</p>
<p><b>SSL_SESSION_free()</b> decrements the reference count of <b>session</b> and removes the <b>SSL_SESSION</b> structure pointed to by <b>session</b> and frees up the allocated memory, if the reference count has reached 0. If <b>session</b> is NULL nothing is done.</p> <h2>NOTES</h2>
<p>SSL_SESSION objects are allocated, when a TLS/SSL handshake operation is successfully completed. Depending on the settings, see <b>SSL_CTX_set_session_cache_mode</b>(3), the SSL_SESSION objects are internally referenced by the SSL_CTX and linked into its session cache. SSL objects may be using the SSL_SESSION object; as a session may be reused, several SSL objects may be using one SSL_SESSION object at the same time. It is therefore crucial to keep the reference count (usage information) correct and not delete an SSL_SESSION object that is still used, as this may lead to program failures due to dangling pointers. These failures may also appear delayed, e.g. when an SSL_SESSION object was completely freed as the reference count incorrectly became 0, but it is still referenced in the internal session cache and the cache list is processed during a <b>SSL_CTX_flush_sessions</b>(3) operation.</p>
<p><b>SSL_SESSION_free()</b> must only be called for SSL_SESSION objects, for which the reference count was explicitly incremented (e.g. by calling <b>SSL_get1_session()</b>, see <b>SSL_get_session</b>(3)) or when the SSL_SESSION object was generated outside a TLS handshake operation, e.g. by using <b>d2i_SSL_SESSION</b>(3). It must not be called on other SSL_SESSION objects, as this would cause incorrect reference counts and therefore program failures.</p> <h2>RETURN VALUES</h2>
<p>SSL_SESSION_new returns a pointer to the newly allocated SSL_SESSION structure or NULL on error.</p>
<p>SSL_SESSION_dup returns a pointer to the new copy or NULL on error.</p>
<p>SSL_SESSION_up_ref returns 1 on success or 0 on error.</p> <h2>SEE ALSO</h2>
<p><b>ssl</b>(7), <b>SSL_get_session</b>(3), <b>SSL_CTX_set_session_cache_mode</b>(3), <b>SSL_CTX_flush_sessions</b>(3), <b>d2i_SSL_SESSION</b>(3)</p> <h2>HISTORY</h2>
<p>The <b>SSL_SESSION_dup()</b> function was added in OpenSSL 1.1.1.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2000-2023 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
