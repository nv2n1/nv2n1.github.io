---
title: "SSL_DOMAIN_FLAG_LEGACY_BLOCKING(3)"
name: "ssl_domain_flag_legacy_blocking"
section: "3"
letter: "s"
url: "/docs/linux/man/3-ssl_domain_flag_legacy_blocking/"
description: "SSL_CTX_set_domain_flags, SSL_CTX_get_domain_flags, SSL_get_domain_flags, SSL_DOMAIN_FLAG_SINGLE_THREAD, SSL_DOMAIN_FLAG_MULTI_THREAD, SSL_DOMAIN_FLAG_THREAD_ASSISTED, SSL_DOMAIN_FLAG_BLOCKING, SSL_DOMAIN_FLAG_LEGACY_BLOCKING – control the concurrency model used by a QUIC domain"
---

<p>SSL_CTX_set_domain_flags, SSL_CTX_get_domain_flags, SSL_get_domain_flags, SSL_DOMAIN_FLAG_SINGLE_THREAD, SSL_DOMAIN_FLAG_MULTI_THREAD, SSL_DOMAIN_FLAG_THREAD_ASSISTED, SSL_DOMAIN_FLAG_BLOCKING, SSL_DOMAIN_FLAG_LEGACY_BLOCKING - control the concurrency model used by a QUIC domain</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 #define SSL_DOMAIN_FLAG_SINGLE_THREAD
 #define SSL_DOMAIN_FLAG_MULTI_THREAD
 #define SSL_DOMAIN_FLAG_LEGACY_BLOCKING
 #define SSL_DOMAIN_FLAG_BLOCKING
 #define SSL_DOMAIN_FLAG_THREAD_ASSISTED
 int SSL_CTX_set_domain_flags(SSL_CTX *ctx, uint64_t flags);
 int SSL_CTX_get_domain_flags(SSL_CTX *ctx, uint64_t *flags);
 int SSL_get_domain_flags(SSL *ssl, uint64_t *flags);</code></pre><h2>DESCRIPTION</h2>
<p><b>SSL_CTX_set_domain_flags()</b> and <b>SSL_CTX_get_domain_flags()</b> set and get the QUIC domain flags on a <b>SSL_CTX</b> using a QUIC <b>SSL_METHOD</b>. These flags determine the concurrency model which is used for a QUIC domain. A detailed introduction to these concepts can be found in <b>openssl-quic-concurrency</b>(7).</p>
<p>Applications may use either one the flags here:</p>
<dl> 
<dt><b>SSL_DOMAIN_FLAG_SINGLE_THREAD</b></dt> 
<dd>Specifying this flag configures the Single-Threaded Concurrency Model (SCM).</dd> 
<dt><b>SSL_DOMAIN_FLAG_MULTI_THREAD</b></dt> 
<dd>Specifying this flag configures the Contentive Concurrency Model (CCM) (unless <b>SSL_DOMAIN_FLAG_THREAD_ASSISTED</b> is also specified). <p>If OpenSSL was built without thread support, this is identical to <b>SSL_DOMAIN_FLAG_SINGLE_THREAD</b>.</p> </dd> 
<dt><b>SSL_DOMAIN_FLAG_THREAD_ASSISTED</b></dt> 
<dd>Specifying this flag configures the Thread-Assisted Concurrency Model (TACM). It implies <b>SSL_DOMAIN_FLAG_MULTI_THREAD</b> and <b>SSL_DOMAIN_FLAG_BLOCKING</b>. <p>This concurrency model is not available if OpenSSL was built without thread support, in which case attempting to configure it will result in an error.</p> </dd> 
<dt><b>SSL_DOMAIN_FLAG_BLOCKING</b></dt> 
<dd>Enable reliable support for blocking I/O calls, allocating whatever OS resources are necessary to realise this. If this flag is specified, <b>SSL_DOMAIN_FLAG_LEGACY_BLOCKING</b> is ignored.</dd> 
<dt><b>SSL_DOMAIN_FLAG_LEGACY_BLOCKING</b></dt> 
<dd>Enables legacy blocking compatibility mode. See &quot;Legacy Blocking Support Compatibility&quot; in <b>openssl-quic-concurrency</b>(7).</dd>
</dl>
<p>Mutually exclusive flag combinations result in an error (for example, combining <b>SSL_DOMAIN_FLAG_SINGLE_THREAD</b> and <b>SSL_DOMAIN_FLAG_MULTI_THREADED</b>).</p>
<p>Because exactly one concurrency model must be chosen, the domain flags cannot be set to 0 and attempting to do so will result in an error.</p>
<p>Changing these flags using <b>SSL_CTX_set_domain_flags()</b> has no effect on QUIC domains which have already been created.</p>
<p>The default set of domain flags set on a newly created <b>SSL_CTX</b> may vary by OpenSSL version, chosen <b>SSL_METHOD</b>, and operating environment. See <b>openssl-quic-concurrency</b>(7) for details. An application can retrieve the default domain flags by calling <b>SSL_CTX_get_domain_flags()</b> immediately after constructing a <b>SSL_CTX</b>.</p>
<p><b>SSL_get_domain_flags()</b> retrieves the domain flags which are effective for a QUIC domain when called on any QUIC SSL object under that domain.</p> <h2>RETURN VALUES</h2>
<p><b>SSL_CTX_set_domain_flags()</b>, <b>SSL_CTX_get_domain_flags()</b> and <b>SSL_get_domain_flags()</b> return 1 on success and 0 on failure.</p>
<p><b>SSL_CTX_set_domain_flags()</b> fails if called with a set of flags which are inconsistent or which cannot be supported given the current environment.</p>
<p><b>SSL_CTX_set_domain_flags()</b> and <b>SSL_CTX_get_domain_flags()</b> fail if called on a <b>SSL_CTX</b> which is not using a QUIC <b>SSL_METHOD</b>.</p>
<p><b>SSL_get_domain_flags()</b> fails if called on a non-QUIC SSL object.</p> <h2>SEE ALSO</h2>
<p><b>SSL_new_domain</b>(3), <b>openssl-quic-concurrency</b>(7)</p> <h2>HISTORY</h2>
<p>These functions were added in OpenSSL 3.5.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2024-2025 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
