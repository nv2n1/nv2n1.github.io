---
title: "BIO_f_readbuffer(3)"
name: "bio_f_readbuffer"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio_f_readbuffer/"
description: "BIO_f_readbuffer – read only buffering BIO that supports BIO_tell() and BIO_seek()"
---

<p>BIO_f_readbuffer – read only buffering BIO that supports BIO_tell() and BIO_seek()</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/bio.h&gt;
 const BIO_METHOD *BIO_f_readbuffer(void);</code></pre><h2>DESCRIPTION</h2>
<p><b>BIO_f_readbuffer()</b> returns the read buffering BIO method.</p>
<p>This BIO filter can be inserted on top of BIO's that do not support <b>BIO_tell()</b> or <b>BIO_seek()</b> (e.g. A file BIO that uses stdin).</p>
<p>Data read from a read buffering BIO comes from an internal buffer which is filled from the next BIO in the chain.</p>
<p><b>BIO_gets()</b> is supported for read buffering BIOs. Writing data to a read buffering BIO is not supported.</p>
<p>Calling <b>BIO_reset()</b> on a read buffering BIO does not clear any buffered data.</p> <h2>NOTES</h2>
<p>Read buffering BIOs implement <b>BIO_read_ex()</b> by using <b>BIO_read_ex()</b> operations on the next BIO (e.g. a file BIO) in the chain and storing the result in an internal buffer, from which bytes are given back to the caller as appropriate for the call. <b>BIO_read_ex()</b> is guaranteed to give the caller the number of bytes it asks for, unless there's an error or end of communication is reached in the next BIO. The internal buffer can grow to cache the entire contents of the next BIO in the chain. <b>BIO_seek()</b> uses the internal buffer, so that it can only seek into data that is already read.</p> <h2>RETURN VALUES</h2>
<p><b>BIO_f_readbuffer()</b> returns the read buffering BIO method.</p> <h2>SEE ALSO</h2>
<p><b>bio</b>(7), <b>BIO_read</b>(3), <b>BIO_gets</b>(3), <b>BIO_reset</b>(3), <b>BIO_ctrl</b>(3).</p> <h2>COPYRIGHT</h2>
<p>Copyright 2021 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
