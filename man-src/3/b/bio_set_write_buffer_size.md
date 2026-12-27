---
title: "BIO_set_write_buffer_size(3)"
name: "bio_set_write_buffer_size"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio_set_write_buffer_size/"
description: "BIO_get_buffer_num_lines, BIO_set_read_buffer_size, BIO_set_write_buffer_size, BIO_set_buffer_size, BIO_set_buffer_read_data, BIO_f_buffer – buffering BIO"
---

<p>BIO_get_buffer_num_lines, BIO_set_read_buffer_size, BIO_set_write_buffer_size, BIO_set_buffer_size, BIO_set_buffer_read_data, BIO_f_buffer – buffering BIO</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/bio.h&gt;
 const BIO_METHOD *BIO_f_buffer(void);
 long BIO_get_buffer_num_lines(BIO *b);
 long BIO_set_read_buffer_size(BIO *b, long size);
 long BIO_set_write_buffer_size(BIO *b, long size);
 long BIO_set_buffer_size(BIO *b, long size);
 long BIO_set_buffer_read_data(BIO *b, void *buf, long num);</code></pre><h2>DESCRIPTION</h2>
<p><b>BIO_f_buffer()</b> returns the buffering BIO method.</p>
<p>Data written to a buffering BIO is buffered and periodically written to the next BIO in the chain. Data read from a buffering BIO comes from an internal buffer which is filled from the next BIO in the chain. Both <b>BIO_gets()</b> and <b>BIO_puts()</b> are supported.</p>
<p>Calling <b>BIO_reset()</b> on a buffering BIO clears any buffered data.</p>
<p><b>BIO_get_buffer_num_lines()</b> returns the number of lines currently buffered.</p>
<p><b>BIO_set_read_buffer_size()</b>, <b>BIO_set_write_buffer_size()</b> and <b>BIO_set_buffer_size()</b> set the read, write or both read and write buffer sizes to <b>size</b>. The initial buffer size is DEFAULT_BUFFER_SIZE, currently 4096. Any attempt to reduce the buffer size below DEFAULT_BUFFER_SIZE is ignored. Any buffered data is cleared when the buffer is resized.</p>
<p><b>BIO_set_buffer_read_data()</b> clears the read buffer and fills it with <b>num</b> bytes of <b>buf</b>. If <b>num</b> is larger than the current buffer size the buffer is expanded.</p> <h2>NOTES</h2>
<p>These functions, other than <b>BIO_f_buffer()</b>, are implemented as macros.</p>
<p>Buffering BIOs implement <b>BIO_read_ex()</b> and <b>BIO_gets()</b> by using <b>BIO_read_ex()</b> operations on the next BIO in the chain and storing the result in an internal buffer, from which bytes are given back to the caller as appropriate for the call; a <b>BIO_gets()</b> is guaranteed to give the caller a whole line, and <b>BIO_read_ex()</b> is guaranteed to give the caller the number of bytes it asks for, unless there's an error or end of communication is reached in the next BIO. By prepending a buffering BIO to a chain it is therefore possible to provide <b>BIO_gets()</b> or exact size <b>BIO_read_ex()</b> functionality if the following BIOs do not support it.</p>
<p>Do not add more than one <b>BIO_f_buffer()</b> to a BIO chain. The result of doing so will force a full read of the size of the internal buffer of the top <b>BIO_f_buffer()</b>, which is 4 KiB at a minimum.</p>
<p>Data is only written to the next BIO in the chain when the write buffer fills or when <b>BIO_flush()</b> is called. It is therefore important to call <b>BIO_flush()</b> whenever any pending data should be written such as when removing a buffering BIO using <b>BIO_pop()</b>. <b>BIO_flush()</b> may need to be retried if the ultimate source/sink BIO is non blocking.</p> <h2>RETURN VALUES</h2>
<p><b>BIO_f_buffer()</b> returns the buffering BIO method.</p>
<p><b>BIO_get_buffer_num_lines()</b> returns the number of lines buffered (may be 0) or a negative value in case of errors.</p>
<p><b>BIO_set_read_buffer_size()</b>, <b>BIO_set_write_buffer_size()</b> and <b>BIO_set_buffer_size()</b> return 1 if the buffer was successfully resized or &lt;=0 for failure.</p>
<p><b>BIO_set_buffer_read_data()</b> returns 1 if the data was set correctly or &lt;=0 if there was an error.</p> <h2>SEE ALSO</h2>
<p><b>bio</b>(7), <b>BIO_reset</b>(3), <b>BIO_flush</b>(3), <b>BIO_pop</b>(3), <b>BIO_ctrl</b>(3).</p> <h2>COPYRIGHT</h2>
<p>Copyright 2000-2020 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
