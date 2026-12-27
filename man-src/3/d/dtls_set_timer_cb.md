---
title: "DTLS_set_timer_cb(3)"
name: "dtls_set_timer_cb"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dtls_set_timer_cb/"
description: "DTLS_timer_cb, DTLS_set_timer_cb – Set callback for controlling DTLS timer duration"
---

<p>DTLS_timer_cb, DTLS_set_timer_cb – Set callback for controlling DTLS timer duration</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 typedef unsigned int (*DTLS_timer_cb)(SSL *s, unsigned int timer_us);
 void DTLS_set_timer_cb(SSL *s, DTLS_timer_cb cb);</code></pre><h2>DESCRIPTION</h2>
<p>This function sets an optional callback function for controlling the timeout interval on the DTLS protocol. The callback function will be called by DTLS for every new DTLS packet that is sent.</p>
<p>The callback should return the timeout interval in micro seconds.</p>
<p>The <i>timer_us</i> parameter of the callback is the last set timeout interval returned. On the first invocation of the callback, this value will be 0.</p>
<p>At the beginning of the connection, if no timeout callback has been set via <b>DTLS_set_timer_cb()</b>, the default timeout value is 1 second. For all subsequent timeouts, the default behavior is to double the duration up to a maximum of 1 minute.</p> <h2>RETURN VALUES</h2>
<p>Returns void.</p> <h2>HISTORY</h2>
<p>The <b>DTLS_set_timer_cb()</b> function was added in OpenSSL 1.1.1.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2017-2025 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
