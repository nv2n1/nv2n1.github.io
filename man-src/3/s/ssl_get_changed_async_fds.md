---
title: "SSL_get_changed_async_fds(3)"
name: "ssl_get_changed_async_fds"
section: "3"
letter: "s"
url: "/docs/linux/man/3-ssl_get_changed_async_fds/"
description: "SSL_waiting_for_async, SSL_get_all_async_fds, SSL_get_changed_async_fds – manage asynchronous operations"
---

<p>SSL_waiting_for_async, SSL_get_all_async_fds, SSL_get_changed_async_fds – manage asynchronous operations</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/async.h&gt;
 #include &lt;openssl/ssl.h&gt;
 int SSL_waiting_for_async(SSL *s);
 int SSL_get_all_async_fds(SSL *s, OSSL_ASYNC_FD *fd, size_t *numfds);
 int SSL_get_changed_async_fds(SSL *s, OSSL_ASYNC_FD *addfd, size_t *numaddfds,
                               OSSL_ASYNC_FD *delfd, size_t *numdelfds);</code></pre><h2>DESCRIPTION</h2>
<p><b>SSL_waiting_for_async()</b> determines whether an SSL connection is currently waiting for asynchronous operations to complete (see the <b>SSL_MODE_ASYNC</b> mode in <b>SSL_CTX_set_mode</b>(3)).</p>
<p><b>SSL_get_all_async_fds()</b> returns a list of file descriptor which can be used in a call to <b>select()</b> or <b>poll()</b> to determine whether the current asynchronous operation has completed or not. A completed operation will result in data appearing as &quot;read ready&quot; on the file descriptor (no actual data should be read from the file descriptor). This function should only be called if the <b>SSL</b> object is currently waiting for asynchronous work to complete (i.e. <b>SSL_ERROR_WANT_ASYNC</b> has been received - see <b>SSL_get_error</b>(3)). Typically the list will only contain one file descriptor. However, if multiple asynchronous capable providers are in use then more than one is possible. The number of file descriptors returned is stored in <i>*numfds</i> and the file descriptors themselves are in <i>*fds</i>. The <i>fds</i> parameter may be NULL in which case no file descriptors are returned but <i>*numfds</i> is still populated. It is the callers responsibility to ensure sufficient memory is allocated at <i>*fds</i> so typically this function is called twice (once with a NULL <i>fds</i> parameter and once without).</p>
<p><b>SSL_get_changed_async_fds()</b> returns a list of the asynchronous file descriptors that have been added and a list that have been deleted since the last <b>SSL_ERROR_WANT_ASYNC</b> was received (or since the <b>SSL</b> object was created if no <b>SSL_ERROR_WANT_ASYNC</b> has been received). Similar to <b>SSL_get_all_async_fds()</b> it is the callers responsibility to ensure that <i>*addfd</i> and <i>*delfd</i> have sufficient memory allocated, although they may be NULL. The number of added fds and the number of deleted fds are stored in <i>*numaddfds</i> and <i>*numdelfds</i> respectively.</p> <h2>RETURN VALUES</h2>
<p><b>SSL_waiting_for_async()</b> will return 1 if the current SSL operation is waiting for an async operation to complete and 0 otherwise.</p>
<p><b>SSL_get_all_async_fds()</b> and <b>SSL_get_changed_async_fds()</b> return 1 on success or 0 on error.</p> <h2>NOTES</h2>
<p>On Windows platforms the <i>&lt;openssl/async.h&gt;</i> header is dependent on some of the types customarily made available by including <i>&lt;windows.h&gt;</i>. The application developer is likely to require control over when the latter is included, commonly as one of the first included headers. Therefore, it is defined as an application developer's responsibility to include <i>&lt;windows.h&gt;</i> prior to <i>&lt;openssl/async.h&gt;</i>.</p> <h2>SEE ALSO</h2>
<p><b>ssl</b>(7), <b>SSL_get_error</b>(3), <b>SSL_CTX_set_mode</b>(3)</p> <h2>HISTORY</h2>
<p>The <b>SSL_waiting_for_async()</b>, <b>SSL_get_all_async_fds()</b> and <b>SSL_get_changed_async_fds()</b> functions were added in OpenSSL 1.1.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2016-2021 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
