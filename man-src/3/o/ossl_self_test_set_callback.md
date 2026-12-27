---
title: "OSSL_SELF_TEST_set_callback(3)"
name: "ossl_self_test_set_callback"
section: "3"
letter: "o"
url: "/docs/linux/man/3-ossl_self_test_set_callback/"
description: "OSSL_SELF_TEST_set_callback, OSSL_SELF_TEST_get_callback – specify a callback for processing self tests"
---

<p>OSSL_SELF_TEST_set_callback, OSSL_SELF_TEST_get_callback – specify a callback for processing self tests</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/self_test.h&gt;
 void OSSL_SELF_TEST_set_callback(OSSL_LIB_CTX *ctx, OSSL_CALLBACK *cb, void *cbarg);
 void OSSL_SELF_TEST_get_callback(OSSL_LIB_CTX *ctx, OSSL_CALLBACK **cb, void **cbarg);</code></pre><h2>DESCRIPTION</h2>
<p>Set or gets the optional application callback (and the callback argument) that is called during self testing. The application callback <b>OSSL_CALLBACK</b>(3) is associated with a <b>OSSL_LIB_CTX</b>. The application callback function receives information about a running self test, and may return a result to the calling self test. See <b>openssl-core.h</b>(7) for further information on the callback.</p> <h2>RETURN VALUES</h2>
<p><b>OSSL_SELF_TEST_get_callback()</b> returns the callback and callback argument that has been set via <b>OSSL_SELF_TEST_set_callback()</b> for the given library context <i>ctx</i>. These returned parameters will be NULL if <b>OSSL_SELF_TEST_set_callback()</b> has not been called.</p> <h2>SEE ALSO</h2>
<p><b>openssl-core.h</b>(7), <b>OSSL_PROVIDER-FIPS</b>(7) <b>OSSL_SELF_TEST_new</b>(3) <b>OSSL_LIB_CTX</b>(3)</p> <h2>HISTORY</h2>
<p>The functions described here were added in OpenSSL 3.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2019-2021 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
