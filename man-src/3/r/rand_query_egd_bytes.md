---
title: "RAND_query_egd_bytes(3)"
name: "rand_query_egd_bytes"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rand_query_egd_bytes/"
description: "RAND_egd, RAND_egd_bytes, RAND_query_egd_bytes – query entropy gathering daemon"
---

<p>RAND_egd, RAND_egd_bytes, RAND_query_egd_bytes – query entropy gathering daemon</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/rand.h&gt;
 int RAND_egd_bytes(const char *path, int num);
 int RAND_egd(const char *path);
 int RAND_query_egd_bytes(const char *path, unsigned char *buf, int num);</code></pre><h2>DESCRIPTION</h2>
<p>On older platforms without a good source of randomness such as &quot;/dev/urandom&quot;, it is possible to query an Entropy Gathering Daemon (EGD) over a local socket to obtain randomness and seed the OpenSSL RNG. The protocol used is defined by the EGDs available at &lt;http://egd.sourceforge.net/&gt; or &lt;http://prngd.sourceforge.net&gt;.</p>
<p><b>RAND_egd_bytes()</b> requests <b>num</b> bytes of randomness from an EGD at the specified socket <b>path</b>, and passes the data it receives into <b>RAND_add()</b>. <b>RAND_egd()</b> is equivalent to <b>RAND_egd_bytes()</b> with <b>num</b> set to 255.</p>
<p><b>RAND_query_egd_bytes()</b> requests <b>num</b> bytes of randomness from an EGD at the specified socket <b>path</b>, where <b>num</b> must be less than 256. If <b>buf</b> is <b>NULL</b>, it is equivalent to <b>RAND_egd_bytes()</b>. If <b>buf</b> is not <b>NULL</b>, then the data is copied to the buffer and <b>RAND_add()</b> is not called.</p>
<p>OpenSSL can be configured at build time to try to use the EGD for seeding automatically.</p> <h2>RETURN VALUES</h2>
<p><b>RAND_egd()</b> and <b>RAND_egd_bytes()</b> return the number of bytes read from the daemon on success, or -1 if the connection failed or the daemon did not return enough data to fully seed the PRNG.</p>
<p><b>RAND_query_egd_bytes()</b> returns the number of bytes read from the daemon on success, or -1 if the connection failed.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-rand_add/">RAND_add</a></b>(3), <b><a href="/docs/linux/man/3-rand_bytes/">RAND_bytes</a></b>(3), <b>RAND</b>(7)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2000-2018 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
