---
title: "BIO_do_connect_retry(3)"
name: "bio_do_connect_retry"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio_do_connect_retry/"
description: "BIO_socket_wait, BIO_wait, BIO_do_connect_retry – BIO connection utility functions"
---

<p>BIO_socket_wait, BIO_wait, BIO_do_connect_retry – BIO connection utility functions</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/bio.h&gt;
 #ifndef OPENSSL_NO_SOCK
 int BIO_socket_wait(int fd, int for_read, time_t max_time);
 #endif
 int BIO_wait(BIO *bio, time_t max_time, unsigned int nap_milliseconds);
 int BIO_do_connect_retry(BIO *bio, int timeout, int nap_milliseconds);</code></pre><h2>DESCRIPTION</h2>
<p><b>BIO_socket_wait()</b> waits on the socket <b>fd</b> for reading if <b>for_read</b> is not 0, else for writing, at most until <b>max_time</b>. It succeeds immediately if <b>max_time</b> == 0 (which means no timeout given).</p>
<p><b>BIO_wait()</b> waits at most until <b>max_time</b> on the given (typically socket-based) <b>bio</b>, for reading if <b>bio</b> is supposed to read, else for writing. It is used by <b>BIO_do_connect_retry()</b> and can be used together <b>BIO_read</b>(3). It succeeds immediately if <b>max_time</b> == 0 (which means no timeout given). If sockets are not available it supports polling by succeeding after sleeping at most the given <b>nap_milliseconds</b> in order to avoid a tight busy loop. Via <b>nap_milliseconds</b> the caller determines the polling granularity.</p>
<p><b>BIO_do_connect_retry()</b> connects via the given <b>bio</b>. It retries <b>BIO_do_connect()</b> as far as needed to reach a definite outcome, i.e., connection succeeded, timeout has been reached, or an error occurred. For nonblocking and potentially even non-socket BIOs it polls every <b>nap_milliseconds</b> and sleeps in between using <b>BIO_wait()</b>. If <b>nap_milliseconds</b> is &lt; 0 then a default value of 100 ms is used. If the <b>timeout</b> parameter is &gt; 0 this indicates the maximum number of seconds to wait until the connection is established or a definite error occurred. A value of 0 enables waiting indefinitely (i.e, no timeout), while a value &lt; 0 means that <b>BIO_do_connect()</b> is tried only once. The function may, directly or indirectly, invoke <b>ERR_clear_error()</b>.</p> <h2>RETURN VALUES</h2>
<p><b>BIO_socket_wait()</b>, <b>BIO_wait()</b>, and <b>BIO_do_connect_retry()</b> return -1 on error, 0 on timeout, and 1 on success.</p> <h2>SEE ALSO</h2>
<p><b>BIO_do_connect</b>(3), <b>BIO_read</b>(3)</p> <h2>HISTORY</h2>
<p><b>BIO_socket_wait()</b>, <b>BIO_wait()</b>, and <b>BIO_do_connect_retry()</b> were added in OpenSSL 3.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2019-2020 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
