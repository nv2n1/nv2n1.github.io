---
title: "SSL_get0_domain(3)"
name: "ssl_get0_domain"
section: "3"
letter: "s"
url: "/docs/linux/man/3-ssl_get0_domain/"
description: "SSL_new_domain, SSL_is_domain, SSL_get0_domain – SSL object interface for managing QUIC event domains"
---

<p>SSL_new_domain, SSL_is_domain, SSL_get0_domain – SSL object interface for managing QUIC event domains</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 SSL *SSL_new_domain(SSL_CTX *ctx, uint64_t flags);
 int SSL_is_domain(SSL *ssl);
 SSL *SSL_get0_domain(SSL *ssl);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>SSL_new_domain()</b> function creates a new QUIC event domain, represented as an SSL object. This is known as a QUIC domain SSL object (QDSO). The concept of a QUIC event domain is discussed in detail in <b>openssl-quic-concurrency</b>(7).</p>
<p>The <i>flags</i> argument to <b>SSL_new_domain()</b> specifies a set of domain flags. If the <i>flags</i> argument to <b>SSL_new_domain()</b> does not specify one of the flags <b>SSL_DOMAIN_FLAG_SINGLE_THREAD</b>, <b>SSL_DOMAIN_FLAG_MULTI_THREAD</b> or <b>SSL_DOMAIN_FLAG_THREAD_ASSISTED</b>, the domain flags configured on the <b>SSL_CTX</b> are inherited as a default and any other flags in <i>flags</i> are added to the set of inherited flags. Otherwise, the domain flags in <i>flags</i> are used. See <b>SSL_CTX_set_domain_flags</b>(3) for details of the available domain flags and how they can be configured on a <b>SSL_CTX</b>.</p>
<p>A QUIC domain SSL object can be managed in the same way as any other SSL object, in that it can be refcounted and freed normally. A QUIC domain SSL object is the parent of a number of child objects such as QUIC listener SSL objects. Once a QUIC domain SSL object has been created, a listener can be created under it using <b>SSL_new_listener_from</b>(3).</p>
<p><b>SSL_is_domain()</b> returns 1 if a SSL object is a QUIC domain SSL object.</p>
<p><b>SSL_get0_domain()</b> obtains a pointer to the QUIC domain SSL object in a SSL object hierarchy (if any).</p>
<p>All SSL objects in a QUIC event domain use the same domain flags, and the domain flags for a QUIC domain cannot be changed after construction.</p> <h3>Supported Operations</h3>
<p>A QUIC domain SSL object exists to contain other QUIC SSL objects and provide unified event handling. As such, it supports only the following operations:</p>
<ul> <li>Standard reference counting and free operations, such as <b>SSL_up_ref</b>(3) and <b>SSL_free</b>(3);</li> <li>Event processing and polling enablement APIs such as <b>SSL_handle_events</b>(3), and <b>SSL_get_event_timeout</b>(3).</li> <li>Creating listeners under the domain using <b>SSL_new_listener_from</b>(3).</li>
</ul>
<p>The basic workflow of using a domain object is as follows:</p>
<ul> <li>Create a new domain object using <b>SSL_new_domain()</b> using a <b>SSL_CTX</b> which uses a supported <b>SSL_METHOD</b> (such as <b>OSSL_QUIC_server_method</b>(3));</li> <li>Create listeners under the domain using <b>SSL_new_listener_from</b>(3).</li>
</ul>
<p>Refer to <b>SSL_new_listener_from</b>(3) for details on using listeners.</p>
<p>Currently, domain SSL objects are only supported for QUIC usage via any QUIC <b>SSL_METHOD</b>.</p> <h2>RETURN VALUES</h2>
<p><b>SSL_new_domain()</b> returns a new domain SSL object or NULL on failure.</p>
<p><b>SSL_is_domain()</b> returns 0 or 1 depending on the type of the SSL object on which it is called.</p>
<p><b>SSL_get0_domain()</b> returns an SSL object pointer (potentially to the same object on which it is called) or NULL.</p> <h2>SEE ALSO</h2>
<p><b>SSL_new_listener_from</b>(3) <b>SSL_handle_events</b>(3), <b>SSL_CTX_set_domain_flags</b>(3), <b>openssl-quic-concurrency</b>(7)</p> <h2>HISTORY</h2>
<p>These functions were added in OpenSSL 3.5.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2024-2025 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
