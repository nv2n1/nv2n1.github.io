---
title: "SSL_get_rpoll_descriptor(3)"
name: "ssl_get_rpoll_descriptor"
section: "3"
letter: "s"
url: "/docs/linux/man/3-ssl_get_rpoll_descriptor/"
description: "SSL_get_rpoll_descriptor, SSL_get_wpoll_descriptor, SSL_net_read_desired, SSL_net_write_desired – obtain information which can be used to determine when network I/O can be performed"
---

<p>SSL_get_rpoll_descriptor, SSL_get_wpoll_descriptor, SSL_net_read_desired, SSL_net_write_desired – obtain information which can be used to determine when network I/O can be performed</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 int SSL_get_rpoll_descriptor(SSL *s, BIO_POLL_DESCRIPTOR *desc);
 int SSL_get_wpoll_descriptor(SSL *s, BIO_POLL_DESCRIPTOR *desc);
 int SSL_net_read_desired(SSL *s);
 int SSL_net_write_desired(SSL *s);</code></pre><h2>DESCRIPTION</h2>
<p>The functions <b>SSL_get_rpoll_descriptor()</b> and <b>SSL_get_wpoll_descriptor()</b> can be used to determine when an SSL object which represents a QUIC connection can perform useful network I/O, so that an application using a QUIC connection SSL object in nonblocking mode can determine when it should call <b>SSL_handle_events()</b>.</p>
<p>On success, these functions output poll descriptors. For more information on poll descriptors, see <b>BIO_get_rpoll_descriptor</b>(3).</p>
<p>The functions <b>SSL_net_read_desired()</b> and <b>SSL_net_write_desired()</b> return 1 or 0 depending on whether the SSL object is currently interested in receiving data from the network and/or writing data to the network respectively. If an SSL object is not interested in reading data from the network at the current time, <b>SSL_net_read_desired()</b> will return 0; likewise, if an SSL object is not interested in writing data to the network at the current time, <b>SSL_net_write_desired()</b> will return 0.</p>
<p>The intention is that an application using QUIC in nonblocking mode can use these calls, in conjunction with <b>SSL_get_event_timeout</b>(3) to wait for network I/O conditions which allow the SSL object to perform useful work. When such a condition arises, <b>SSL_handle_events</b>(3) should be called.</p>
<p>In particular, the expected usage is as follows:</p>
<ul> <li><b>SSL_handle_events()</b> should be called whenever the timeout returned by <b>SSL_get_event_timeout</b>(3) (if any) expires</li> <li>If the last call to <b>SSL_net_read_desired()</b> returned 1, <b>SSL_handle_events()</b> should be called whenever the poll descriptor output by <b>SSL_get_rpoll_descriptor()</b> becomes readable.</li> <li>If the last call to <b>SSL_net_write_desired()</b> returned 1, <b>SSL_handle_events()</b> should be called whenever the poll descriptor output by <b>SSL_get_wpoll_descriptor()</b> becomes writable.</li>
</ul>
<p>The return values of the <b>SSL_net_read_desired()</b> and <b>SSL_net_write_desired()</b> functions may change in response to any call to the SSL object other than <b>SSL_net_read_desired()</b>, <b>SSL_net_write_desired()</b>, <b>SSL_get_rpoll_descriptor()</b>, <b>SSL_get_wpoll_descriptor()</b> and <b>SSL_get_event_timeout()</b>.</p>
<p>On non-QUIC SSL objects, calls to <b>SSL_get_rpoll_descriptor()</b> and <b>SSL_get_wpoll_descriptor()</b> function the same as calls to <b>BIO_get_rpoll_descriptor()</b> and <b>BIO_get_wpoll_descriptor()</b> on the respective read and write BIOs configured on the SSL object.</p>
<p>On non-QUIC SSL objects, calls to <b>SSL_net_read_desired()</b> and <b>SSL_net_write_desired()</b> function identically to calls to <b>SSL_want_read()</b> and <b>SSL_want_write()</b> respectively.</p> <h2>RETURN VALUES</h2>
<p>These functions return 1 on success and 0 on failure.</p> <h2>SEE ALSO</h2>
<p><b>SSL_handle_events</b>(3), <b>SSL_get_event_timeout</b>(3), <b>ssl</b>(7)</p> <h2>HISTORY</h2>
<p>The <b>SSL_get_rpoll_descriptor()</b>, <b>SSL_get_wpoll_descriptor()</b>, <b>SSL_net_read_desired()</b> and <b>SSL_net_write_desired()</b> functions were added in OpenSSL 3.2.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2022-2023 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
