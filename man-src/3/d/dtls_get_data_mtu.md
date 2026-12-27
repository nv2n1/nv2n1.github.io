---
title: "DTLS_get_data_mtu(3)"
name: "dtls_get_data_mtu"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dtls_get_data_mtu/"
description: "DTLS_get_data_mtu – Get maximum data payload size"
---

<p>DTLS_get_data_mtu – Get maximum data payload size</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 size_t DTLS_get_data_mtu(const SSL *ssl);</code></pre><h2>DESCRIPTION</h2>
<p>This function obtains the maximum data payload size for the established DTLS connection <b>ssl</b>, based on the DTLS record MTU and the overhead of the DTLS record header, encryption and authentication currently in use.</p> <h2>RETURN VALUES</h2>
<p>Returns the maximum data payload size on success, or 0 on failure.</p> <h2>HISTORY</h2>
<p>The <b>DTLS_get_data_mtu()</b> function was added in OpenSSL 1.1.1.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2016 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
