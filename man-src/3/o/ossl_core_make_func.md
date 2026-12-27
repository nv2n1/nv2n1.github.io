---
title: "OSSL_CORE_MAKE_FUNC(3)"
name: "ossl_core_make_func"
section: "3"
letter: "o"
url: "/docs/linux/man/3-ossl_core_make_func/"
description: "OSSL_CORE_MAKE_FUNC, SSL_OP_BIT, EXT_UTF8STRING – OpenSSL reserved symbols"
---

<p>OSSL_CORE_MAKE_FUNC, SSL_OP_BIT, EXT_UTF8STRING – OpenSSL reserved symbols</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/core_dispatch.h&gt;
 #define OSSL_CORE_MAKE_FUNC(type,name,args)
 #define SSL_OP_BIT(n)
 #define EXT_UTF8STRING(nid)</code></pre><h2>DESCRIPTION</h2>
<p>There are certain macros that may appear in OpenSSL header files that are reserved for internal use. They should not be used by applications or assumed to exist.</p>
<p>All the macros listed in the synopsis above are reserved.</p> <h2>RETURN VALUES</h2>
<p>Not applicable.</p> <h2>HISTORY</h2>
<p>These macro functions were added in OpenSSL 3.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2021-2025 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
