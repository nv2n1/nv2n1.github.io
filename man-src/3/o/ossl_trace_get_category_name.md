---
title: "OSSL_trace_get_category_name(3)"
name: "ossl_trace_get_category_name"
section: "3"
letter: "o"
url: "/docs/linux/man/3-ossl_trace_get_category_name/"
description: "OSSL_trace_get_category_num, OSSL_trace_get_category_name – OpenSSL tracing information functions"
---

<p>OSSL_trace_get_category_num, OSSL_trace_get_category_name – OpenSSL tracing information functions</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/trace.h&gt;
 int OSSL_trace_get_category_num(const char *name);
 const char *OSSL_trace_get_category_name(int num);</code></pre><h2>DESCRIPTION</h2>
<p><b>OSSL_trace_get_category_num()</b> gives the category number corresponding to the given &quot;name&quot;.</p>
<p><b>OSSL_trace_get_category_name()</b> gives the category name corresponding to the given &quot;num&quot;.</p> <h2>RETURN VALUES</h2>
<p><b>OSSL_trace_get_category_num()</b> returns the category number if the given &quot;name&quot; is a recognised category name, otherwise -1.</p>
<p><b>OSSL_trace_get_category_name()</b> returns the category name if the given &quot;num&quot; is a recognised category number, otherwise NULL.</p> <h2>HISTORY</h2>
<p>The OpenSSL Tracing API was added ino OpenSSL 3.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2019 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
