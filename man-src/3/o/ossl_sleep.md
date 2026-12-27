---
title: "OSSL_sleep(3)"
name: "ossl_sleep"
section: "3"
letter: "o"
url: "/docs/linux/man/3-ossl_sleep/"
description: "OSSL_sleep – delay execution for a specified number of milliseconds"
---

<p>OSSL_sleep – delay execution for a specified number of milliseconds</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/crypto.h&gt;
 void OSSL_sleep(uint64_t millis);</code></pre><h2>DESCRIPTION</h2>
<p><b>OSSL_sleep()</b> is a convenience function to delay execution of the calling thread for (at least) <i>millis</i> milliseconds. The delay is not guaranteed; it may be affected by system activity, by the time spent processing the call, limitation on the underlying system call parameter size or by system timer granularity.</p>
<p>In particular on Windows the maximum amount of time it will sleep is 49 days and on systems where the regular <b><a href="/docs/linux/man/3-sleep/">sleep</a></b>(3) is used as the underlying system call the maximum sleep time is about 136 years.</p> <h2>RETURN VALUES</h2>
<p><b>OSSL_sleep()</b> does not return any value.</p> <h2>HISTORY</h2>
<p><b>OSSL_sleep()</b> was added in OpenSSL 3.2.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2022-2023 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
