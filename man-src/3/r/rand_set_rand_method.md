---
title: "rand_set_rand_method(3)"
name: "rand_set_rand_method"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rand_set_rand_method/"
description: "RAND_set_rand_method, RAND_get_rand_method, RAND_OpenSSL – select RAND method"
---

<p>RAND_set_rand_method, RAND_get_rand_method, RAND_OpenSSL – select RAND method</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/rand.h&gt;</code></pre><p>The following functions have been deprecated since OpenSSL 3.0, and can be hidden entirely by defining OPENSSL_API_COMPAT with a suitable version value, see openssl_user_macros(7):</p><pre><code> RAND_METHOD *RAND_OpenSSL(void);
 int RAND_set_rand_method(const RAND_METHOD *meth);
 const RAND_METHOD *RAND_get_rand_method(void);</code></pre><h2>DESCRIPTION</h2>
<p>All of the functions described on this page are deprecated. Applications should instead use <b>RAND_set_DRBG_type</b>(3), <b>EVP_RAND</b>(3) and <b>EVP_RAND</b>(7).</p>
<p>A <b>RAND_METHOD</b> specifies the functions that OpenSSL uses for random number generation.</p>
<p><b>RAND_OpenSSL()</b> returns the default <b>RAND_METHOD</b> implementation by OpenSSL. This implementation ensures that the PRNG state is unique for each thread.</p>
<p><b>RAND_set_rand_method()</b> makes <b>meth</b> the method for PRNG use.</p>
<p><b>RAND_get_rand_method()</b> returns a pointer to the current <b>RAND_METHOD</b>.</p> <h2>THE RAND_METHOD STRUCTURE</h2>
<pre> typedef struct rand_meth_st {
     int (*seed)(const void *buf, int num);
     int (*bytes)(unsigned char *buf, int num);
     void (*cleanup)(void);
     int (*add)(const void *buf, int num, double entropy);
     int (*pseudorand)(unsigned char *buf, int num);
     int (*status)(void);
 } RAND_METHOD;
</pre>
<p>The fields point to functions that are used by, in order, <b>RAND_seed()</b>, <b>RAND_bytes()</b>, internal RAND cleanup, <b>RAND_add()</b>, <b>RAND_pseudo_rand()</b> and <b>RAND_status()</b>. Each pointer may be NULL if the function is not implemented.</p> <h2>RETURN VALUES</h2>
<p><b>RAND_set_rand_method()</b> returns 1 on success and 0 on failure. <b>RAND_get_rand_method()</b> and <b>RAND_OpenSSL()</b> return pointers to the respective methods.</p> <h2>SEE ALSO</h2>
<p><b>EVP_RAND</b>(3), <b>RAND_set_DRBG_type</b>(3), <b><a href="/docs/linux/man/3-rand_bytes/">RAND_bytes</a></b>(3), <b>EVP_RAND</b>(7), <b>RAND</b>(7)</p> <h2>HISTORY</h2>
<p>All of these functions were deprecated in OpenSSL 3.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2000-2021 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
