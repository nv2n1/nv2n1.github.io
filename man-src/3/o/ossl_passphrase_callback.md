---
title: "OSSL_PASSPHRASE_CALLBACK(3)"
name: "ossl_passphrase_callback"
section: "3"
letter: "o"
url: "/docs/linux/man/3-ossl_passphrase_callback/"
description: "OSSL_CALLBACK, OSSL_PASSPHRASE_CALLBACK – OpenSSL Core type to define callbacks"
---

<p>OSSL_CALLBACK, OSSL_PASSPHRASE_CALLBACK – OpenSSL Core type to define callbacks</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/core.h&gt;
 typedef int (OSSL_CALLBACK)(const OSSL_PARAM params[], void *arg);
 typedef int (OSSL_PASSPHRASE_CALLBACK)(char *pass, size_t pass_size,
                                        size_t *pass_len,
                                        const OSSL_PARAM params[],
                                        void *arg);</code></pre><h2>DESCRIPTION</h2>
<p>For certain events or activities, provider functionality may need help from the application or the calling OpenSSL libraries themselves. For example, user input or direct (possibly optional) user output could be implemented this way.</p>
<p>Callback functions themselves are always provided by or through the calling OpenSSL libraries, along with a generic pointer to data <i>arg</i>. As far as the function receiving the pointer to the function pointer and <i>arg</i> is concerned, the data that <i>arg</i> points at is opaque, and the pointer should simply be passed back to the callback function when it's called.</p>
<dl> 
<dt><b>OSSL_CALLBACK</b></dt> 
<dd>This is a generic callback function. When calling this callback function, the caller is expected to build an <b>OSSL_PARAM</b>(3) array of data it wants or is expected to pass back, and pass that as <i>params</i>, as well as the opaque data pointer it received, as <i>arg</i>.</dd> 
<dt><b>OSSL_PASSPHRASE_CALLBACK</b></dt> 
<dd>This is a specialised callback function, used specifically to prompt the user for a passphrase. When calling this callback function, a buffer to store the pass phrase needs to be given with <i>pass</i>, and its size with <i>pass_size</i>. The length of the prompted pass phrase will be given back in <i>*pass_len</i>. <p>Additional parameters can be passed with the <b>OSSL_PARAM</b>(3) array <i>params</i>,</p> </dd>
</dl> <h2>RETURN VALUES</h2>
<p>Functions of type <b>OSSL_CALLBACK</b> and <b>OSSL_PASSPHRASE_CALLBACK</b> must return 1 on success and 0 on failure.</p> <h2>SEE ALSO</h2>
<p><b>openssl-core.h</b>(7)</p> <h2>HISTORY</h2>
<p>The types described here were added in OpenSSL 3.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2022 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
