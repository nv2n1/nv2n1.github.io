---
title: "rand_cleanup(3)"
name: "rand_cleanup"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rand_cleanup/"
description: "RAND_cleanup – erase the PRNG state"
---

<p>RAND_cleanup – erase the PRNG state</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/rand.h&gt;</code></pre><p>The following function has been deprecated since OpenSSL 1.1.0, and can be hidden entirely by defining OPENSSL_API_COMPAT with a suitable version value, see openssl_user_macros(7):</p><pre><code> void RAND_cleanup(void);</code></pre><h2>DESCRIPTION</h2>
<p>Prior to OpenSSL 1.1.0, <b>RAND_cleanup()</b> released all resources used by the PRNG. As of version 1.1.0, it does nothing and should not be called, since no explicit initialisation or de-initialisation is necessary. See <b>OPENSSL_init_crypto</b>(3).</p> <h2>RETURN VALUES</h2>
<p><b>RAND_cleanup()</b> returns no value.</p> <h2>SEE ALSO</h2>
<p><b>RAND</b>(7)</p> <h2>HISTORY</h2>
<p><b>RAND_cleanup()</b> was deprecated in OpenSSL 1.1.0; do not use it. See <b>OPENSSL_init_crypto</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2000-2020 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
