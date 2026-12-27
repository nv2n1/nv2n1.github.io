---
title: "SSL_set0_wbio(3)"
name: "ssl_set0_wbio"
section: "3"
letter: "s"
url: "/docs/linux/man/3-ssl_set0_wbio/"
description: "SSL_set_bio, SSL_set0_rbio, SSL_set0_wbio – connect the SSL object with a BIO"
---

<p>SSL_set_bio, SSL_set0_rbio, SSL_set0_wbio – connect the SSL object with a BIO</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 void SSL_set_bio(SSL *ssl, BIO *rbio, BIO *wbio);
 void SSL_set0_rbio(SSL *s, BIO *rbio);
 void SSL_set0_wbio(SSL *s, BIO *wbio);</code></pre><h2>DESCRIPTION</h2>
<p><b>SSL_set0_rbio()</b> connects the BIO <b>rbio</b> for the read operations of the <b>ssl</b> object. The SSL engine inherits the behaviour of <b>rbio</b>. If the BIO is nonblocking then the <b>ssl</b> object will also have nonblocking behaviour. This function transfers ownership of <b>rbio</b> to <b>ssl</b>. It will be automatically freed using <b>BIO_free_all</b>(3) when the <b>ssl</b> is freed. On calling this function, any existing <b>rbio</b> that was previously set will also be freed via a call to <b>BIO_free_all</b>(3) (this includes the case where the <b>rbio</b> is set to the same value as previously).</p>
<p>If using a custom BIO, <b>rbio</b> must implement either <b>BIO_meth_set_read_ex</b>(3) or <b>BIO_meth_set_read</b>(3).</p>
<p><b>SSL_set0_wbio()</b> works in the same as <b>SSL_set0_rbio()</b> except that it connects the BIO <b>wbio</b> for the write operations of the <b>ssl</b> object. Note that if the rbio and wbio are the same then <b>SSL_set0_rbio()</b> and <b>SSL_set0_wbio()</b> each take ownership of one reference. Therefore, it may be necessary to increment the number of references available using <b>BIO_up_ref</b>(3) before calling the set0 functions.</p>
<p>If using a custom BIO, <b>wbio</b> must implement <b>BIO_meth_set_write_ex</b>(3) or <b>BIO_meth_set_write</b>(3). It additionally must implement <b>BIO_flush</b>(3) using <b>BIO_CTRL_FLUSH</b> and <b>BIO_meth_set_ctrl</b>(3). If flushing is unnecessary with <b>wbio</b>, <b>BIO_flush</b>(3) should return one and do nothing.</p>
<p><b>SSL_set_bio()</b> is similar to <b>SSL_set0_rbio()</b> and <b>SSL_set0_wbio()</b> except that it connects both the <b>rbio</b> and the <b>wbio</b> at the same time, and transfers the ownership of <b>rbio</b> and <b>wbio</b> to <b>ssl</b> according to the following set of rules:</p>
<ul> <li>If neither the <b>rbio</b> or <b>wbio</b> have changed from their previous values then nothing is done.</li> <li>If the <b>rbio</b> and <b>wbio</b> parameters are different and both are different to their previously set values then one reference is consumed for the rbio and one reference is consumed for the wbio.</li> <li>If the <b>rbio</b> and <b>wbio</b> parameters are the same and the <b>rbio</b> is not the same as the previously set value then one reference is consumed.</li> <li>If the <b>rbio</b> and <b>wbio</b> parameters are the same and the <b>rbio</b> is the same as the previously set value, then no additional references are consumed.</li> <li>If the <b>rbio</b> and <b>wbio</b> parameters are different and the <b>rbio</b> is the same as the previously set value then one reference is consumed for the <b>wbio</b> and no references are consumed for the <b>rbio</b>.</li> <li>If the <b>rbio</b> and <b>wbio</b> parameters are different and the <b>wbio</b> is the same as the previously set value and the old <b>rbio</b> and <b>wbio</b> values were the same as each other then one reference is consumed for the <b>rbio</b> and no references are consumed for the <b>wbio</b>.</li> <li>If the <b>rbio</b> and <b>wbio</b> parameters are different and the <b>wbio</b> is the same as the previously set value and the old <b>rbio</b> and <b>wbio</b> values were different to each other, then one reference is consumed for the <b>rbio</b> and one reference is consumed for the <b>wbio</b>.</li>
</ul>
<p>Because of this complexity, this function should be avoided; use <b>SSL_set0_rbio()</b> and <b>SSL_set0_wbio()</b> instead.</p>
<p>Where a new BIO is set on a QUIC connection SSL object, blocking mode will be disabled on that SSL object if the BIO cannot support blocking mode. If another BIO is subsequently set on the SSL object which can support blocking mode, blocking mode will not be automatically re-enabled. For more information, see <b>SSL_set_blocking_mode</b>(3).</p> <h2>RETURN VALUES</h2>
<p><b>SSL_set_bio()</b>, <b>SSL_set0_rbio()</b> and <b>SSL_set0_wbio()</b> cannot fail.</p> <h2>SEE ALSO</h2>
<p><b>SSL_get_rbio</b>(3), <b>SSL_connect</b>(3), <b>SSL_accept</b>(3), <b>SSL_shutdown</b>(3), <b>ssl</b>(7), <b>bio</b>(7)</p> <h2>HISTORY</h2>
<p><b>SSL_set0_rbio()</b> and <b>SSL_set0_wbio()</b> were added in OpenSSL 1.1.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2000-2023 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
