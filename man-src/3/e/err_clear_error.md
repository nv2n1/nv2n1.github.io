---
title: "ERR_clear_error(3)"
name: "err_clear_error"
section: "3"
letter: "e"
url: "/docs/linux/man/3-err_clear_error/"
description: "ERR_clear_error – clear the error queue"
---

<p>ERR_clear_error – clear the error queue</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/err.h&gt;
 void ERR_clear_error(void);</code></pre><h2>DESCRIPTION</h2>
<p><b>ERR_clear_error()</b> empties the current thread's error queue.</p> <h2>RETURN VALUES</h2>
<p><b>ERR_clear_error()</b> has no return value.</p> <h2>SEE ALSO</h2>
<p><b>ERR_get_error</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2000-2017 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
