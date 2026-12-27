---
title: "i2o_SCT_LIST(3)"
name: "i2o_sct_list"
section: "3"
letter: "i"
url: "/docs/linux/man/3-i2o_sct_list/"
description: "o2i_SCT_LIST, i2o_SCT_LIST, o2i_SCT, i2o_SCT – decode and encode Signed Certificate Timestamp lists in TLS wire format"
---

<p>o2i_SCT_LIST, i2o_SCT_LIST, o2i_SCT, i2o_SCT – decode and encode Signed Certificate Timestamp lists in TLS wire format</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ct.h&gt;
 STACK_OF(SCT) *o2i_SCT_LIST(STACK_OF(SCT) **a, const unsigned char **pp,
                             size_t len);
 int i2o_SCT_LIST(const STACK_OF(SCT) *a, unsigned char **pp);
 SCT *o2i_SCT(SCT **psct, const unsigned char **in, size_t len);
 int i2o_SCT(const SCT *sct, unsigned char **out);</code></pre><h2>DESCRIPTION</h2>
<p>The SCT_LIST and SCT functions are very similar to the i2d and d2i family of functions, except that they convert to and from TLS wire format, as described in RFC 6962. See <b>d2i_SCT_LIST</b>(3) for more information about how the parameters are treated and the return values.</p> <h2>RETURN VALUES</h2>
<p>All of the functions have return values consistent with those stated for <b>d2i_SCT_LIST</b>(3) and <b>i2d_SCT_LIST</b>(3).</p> <h2>SEE ALSO</h2>
<p><b>ct</b>(7), <b>d2i_SCT_LIST</b>(3), <b>i2d_SCT_LIST</b>(3)</p> <h2>HISTORY</h2>
<p>These functions were added in OpenSSL 1.1.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2016 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
