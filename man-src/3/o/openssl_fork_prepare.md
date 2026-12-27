---
title: "OPENSSL_fork_prepare(3)"
name: "openssl_fork_prepare"
section: "3"
letter: "o"
url: "/docs/linux/man/3-openssl_fork_prepare/"
description: "OPENSSL_fork_prepare, OPENSSL_fork_parent, OPENSSL_fork_child – OpenSSL fork handlers"
---

<p>OPENSSL_fork_prepare, OPENSSL_fork_parent, OPENSSL_fork_child – OpenSSL fork handlers</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/crypto.h&gt;</code></pre><p>The following functions have been deprecated since OpenSSL 3.0, and can be hidden entirely by defining OPENSSL_API_COMPAT with a suitable version value, see openssl_user_macros(7):</p><pre><code> void OPENSSL_fork_prepare(void);
 void OPENSSL_fork_parent(void);
 void OPENSSL_fork_child(void);</code></pre><h2>DESCRIPTION</h2>
<p>These methods are currently unused, and as such, no replacement methods are required or planned.</p>
<p>OpenSSL has state that should be reset when a process forks. For example, the entropy pool used to generate random numbers (and therefore encryption keys) should not be shared across multiple programs. The <b>OPENSSL_fork_prepare()</b>, <b>OPENSSL_fork_parent()</b>, and <b>OPENSSL_fork_child()</b> functions are used to reset this internal state.</p>
<p>Platforms without <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2) will probably not need to use these functions. Platforms with <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2) but without <b><a href="/docs/linux/man/3-pthread_atfork/">pthread_atfork</a></b>(3) will probably need to call them manually, as described in the following paragraph. Platforms such as Linux that have both functions will normally not need to call these functions as the OpenSSL library will do so automatically.</p>
<p><b>OPENSSL_init_crypto</b>(3) will register these functions with the appropriate handler, when the <b>OPENSSL_INIT_ATFORK</b> flag is used. For other applications, these functions can be called directly. They should be used according to the calling sequence described by the <b><a href="/docs/linux/man/3-pthread_atfork/">pthread_atfork</a></b>(3) documentation, which is summarized here. <b>OPENSSL_fork_prepare()</b> should be called before a <b>fork()</b> is done. After the <b>fork()</b> returns, the parent process should call <b>OPENSSL_fork_parent()</b> and the child process should call <b>OPENSSL_fork_child()</b>.</p> <h2>RETURN VALUES</h2>
<p><b>OPENSSL_fork_prepare()</b>, <b>OPENSSL_fork_parent()</b> and <b>OPENSSL_fork_child()</b> do not return values.</p> <h2>SEE ALSO</h2>
<p><b>OPENSSL_init_crypto</b>(3)</p> <h2>HISTORY</h2>
<p>These functions were added in OpenSSL 1.1.1.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2017-2020 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
