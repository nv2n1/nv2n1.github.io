---
title: "OPENSSL_Applink(3)"
name: "openssl_applink"
section: "3"
letter: "o"
url: "/docs/linux/man/3-openssl_applink/"
description: "OPENSSL_Applink – glue between OpenSSL BIO and Win32 compiler run-time"
---

<p>OPENSSL_Applink – glue between OpenSSL BIO and Win32 compiler run-time</p> <h2>SYNOPSIS</h2>
<pre><code> __declspec(dllexport) void **OPENSSL_Applink();</code></pre><h2>DESCRIPTION</h2>
<p>OPENSSL_Applink is application-side interface which provides a glue between OpenSSL BIO layer and Win32 compiler run-time environment. Even though it appears at application side, it's essentially OpenSSL private interface. For this reason application developers are not expected to implement it, but to compile provided module with compiler of their choice and link it into the target application. The referred module is available as <i>applink.c</i>, located alongside the public header files (only on the platforms where applicable).</p> <h2>RETURN VALUES</h2>
<p>Not available.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2004-2018 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
