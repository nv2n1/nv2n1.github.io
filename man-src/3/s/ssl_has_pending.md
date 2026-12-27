---
title: "SSL_has_pending(3)"
name: "ssl_has_pending"
section: "3"
letter: "s"
url: "/docs/linux/man/3-ssl_has_pending/"
description: "SSL_pending, SSL_has_pending – check for readable bytes buffered in an SSL object"
---

<p>SSL_pending, SSL_has_pending – check for readable bytes buffered in an SSL object</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 int SSL_pending(const SSL *ssl);
 int SSL_has_pending(const SSL *s);</code></pre><h2>DESCRIPTION</h2>
<p>Data is received in whole blocks known as records from the peer. A whole record is processed (e.g. decrypted) in one go and is buffered by OpenSSL until it is read by the application via a call to <b>SSL_read_ex</b>(3) or <b>SSL_read</b>(3).</p>
<p><b>SSL_pending()</b> returns the number of bytes which have been processed, buffered and are available inside <b>ssl</b> for immediate read.</p>
<p>If the <b>SSL</b> object's <i>read_ahead</i> flag is set (see <b>SSL_CTX_set_read_ahead</b>(3)), additional protocol bytes (beyond the current record) may have been read containing more TLS/SSL records. This also applies to DTLS and pipelining (see <b>SSL_CTX_set_split_send_fragment</b>(3)). These additional bytes will be buffered by OpenSSL but will remain unprocessed until they are needed. As these bytes are still in an unprocessed state <b>SSL_pending()</b> will ignore them. Therefore, it is possible for no more bytes to be readable from the underlying BIO (because OpenSSL has already read them) and for <b>SSL_pending()</b> to return 0, even though readable application data bytes are available (because the data is in unprocessed buffered records).</p>
<p><b>SSL_has_pending()</b> returns 1 if <b>s</b> has buffered data (whether processed or unprocessed) and 0 otherwise. Note that it is possible for <b>SSL_has_pending()</b> to return 1, and then a subsequent call to <b>SSL_read_ex()</b> or <b>SSL_read()</b> to return no data because the unprocessed buffered data when processed yielded no application data (for example this can happen during renegotiation). It is also possible in this scenario for <b>SSL_has_pending()</b> to continue to return 1 even after an <b>SSL_read_ex()</b> or <b>SSL_read()</b> call because the buffered and unprocessed data is not yet processable (e.g. because OpenSSL has only received a partial record so far).</p> <h2>RETURN VALUES</h2>
<p><b>SSL_pending()</b> returns the number of buffered and processed application data bytes that are pending and are available for immediate read. <b>SSL_has_pending()</b> returns 1 if there is buffered record data in the SSL object and 0 otherwise.</p> <h2>SEE ALSO</h2>
<p><b>SSL_read_ex</b>(3), <b>SSL_read</b>(3), <b>SSL_CTX_set_read_ahead</b>(3), <b>SSL_CTX_set_split_send_fragment</b>(3), <b>ssl</b>(7)</p> <h2>HISTORY</h2>
<p>The <b>SSL_has_pending()</b> function was added in OpenSSL 1.1.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2000-2020 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
