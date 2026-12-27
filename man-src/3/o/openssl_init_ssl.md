---
title: "OPENSSL_init_ssl(3)"
name: "openssl_init_ssl"
section: "3"
letter: "o"
url: "/docs/linux/man/3-openssl_init_ssl/"
description: "OPENSSL_init_ssl – OpenSSL (libssl and libcrypto) initialisation"
---

<p>OPENSSL_init_ssl – OpenSSL (libssl and libcrypto) initialisation</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 int OPENSSL_init_ssl(uint64_t opts, const OPENSSL_INIT_SETTINGS *settings);</code></pre><h2>DESCRIPTION</h2>
<p>During normal operation OpenSSL (libssl and libcrypto) will allocate various resources at start up that must, subsequently, be freed on close down of the library. Additionally some resources are allocated on a per thread basis (if the application is multi-threaded), and these resources must be freed prior to the thread closing.</p>
<p>As of version 1.1.0 OpenSSL will automatically allocate all resources that it needs so no explicit initialisation is required. Similarly it will also automatically deinitialise as required.</p>
<p>However, there may be situations when explicit initialisation is desirable or needed, for example when some nondefault initialisation is required. The function <b>OPENSSL_init_ssl()</b> can be used for this purpose. Calling this function will explicitly initialise BOTH libcrypto and libssl. To explicitly initialise ONLY libcrypto see the <b>OPENSSL_init_crypto</b>(3) function.</p>
<p>Numerous internal OpenSSL functions call <b>OPENSSL_init_ssl()</b>. Therefore, in order to perform nondefault initialisation, <b>OPENSSL_init_ssl()</b> MUST be called by application code prior to any other OpenSSL function calls.</p>
<p>The <b>opts</b> parameter specifies which aspects of libssl and libcrypto should be initialised. Valid options for libcrypto are described on the <b>OPENSSL_init_crypto</b>(3) page. In addition to any libcrypto specific option the following libssl options can also be used:</p>
<dl> 
<dt>OPENSSL_INIT_NO_LOAD_SSL_STRINGS</dt> 
<dd>Suppress automatic loading of the libssl error strings. This option is not a default option. Once selected subsequent calls to <b>OPENSSL_init_ssl()</b> with the option <b>OPENSSL_INIT_LOAD_SSL_STRINGS</b> will be ignored.</dd> 
<dt>OPENSSL_INIT_LOAD_SSL_STRINGS</dt> 
<dd>Automatic loading of the libssl error strings. This option is a default option. Once selected subsequent calls to <b>OPENSSL_init_ssl()</b> with the option <b>OPENSSL_INIT_LOAD_SSL_STRINGS</b> will be ignored.</dd>
</dl>
<p><b>OPENSSL_init_ssl()</b> takes a <b>settings</b> parameter which can be used to set parameter values. See <b>OPENSSL_init_crypto</b>(3) for details.</p> <h2>RETURN VALUES</h2>
<p>The function <b>OPENSSL_init_ssl()</b> returns 1 on success or 0 on error.</p> <h2>SEE ALSO</h2>
<p><b>OPENSSL_init_crypto</b>(3)</p> <h2>HISTORY</h2>
<p>The <b>OPENSSL_init_ssl()</b> function was added in OpenSSL 1.1.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2016-2020 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
