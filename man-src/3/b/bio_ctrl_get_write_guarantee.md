---
title: "BIO_ctrl_get_write_guarantee(3)"
name: "bio_ctrl_get_write_guarantee"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio_ctrl_get_write_guarantee/"
description: "BIO_s_bio, BIO_make_bio_pair, BIO_destroy_bio_pair, BIO_shutdown_wr, BIO_set_write_buf_size, BIO_get_write_buf_size, BIO_new_bio_pair, BIO_get_write_guarantee, BIO_ctrl_get_write_guarantee, BIO_get_read_request, BIO_ctrl_get_read_request, BIO_ctrl_reset_read_request, BIO_nread0, BIO_nread, BIO_nwrite0, BIO_nwrite – BIO pair BIO"
---

<p>BIO_s_bio, BIO_make_bio_pair, BIO_destroy_bio_pair, BIO_shutdown_wr, BIO_set_write_buf_size, BIO_get_write_buf_size, BIO_new_bio_pair, BIO_get_write_guarantee, BIO_ctrl_get_write_guarantee, BIO_get_read_request, BIO_ctrl_get_read_request, BIO_ctrl_reset_read_request, BIO_nread0, BIO_nread, BIO_nwrite0, BIO_nwrite - BIO pair BIO</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/bio.h&gt;
 const BIO_METHOD *BIO_s_bio(void);
 int BIO_make_bio_pair(BIO *b1, BIO *b2);
 int BIO_destroy_bio_pair(BIO *b);
 int BIO_shutdown_wr(BIO *b);
 int BIO_set_write_buf_size(BIO *b, long size);
 size_t BIO_get_write_buf_size(BIO *b, long size);
 int BIO_new_bio_pair(BIO **bio1, size_t writebuf1, BIO **bio2, size_t writebuf2);
 int BIO_get_write_guarantee(BIO *b);
 size_t BIO_ctrl_get_write_guarantee(BIO *b);
 int BIO_get_read_request(BIO *b);
 size_t BIO_ctrl_get_read_request(BIO *b);
 int BIO_ctrl_reset_read_request(BIO *b);
 int BIO_nread0(BIO *bio, char **buf);
 int BIO_nread(BIO *bio, char **buf, int num);
 int BIO_nwrite0(BIO *bio, char **buf);
 int BIO_nwrite(BIO *bio, char **buf, int num);</code></pre><h2>DESCRIPTION</h2>
<p><b>BIO_s_bio()</b> returns the method for a BIO pair. A BIO pair is a pair of source/sink BIOs where data written to either half of the pair is buffered and can be read from the other half. Both halves must usually by handled by the same application thread since no locking is done on the internal data structures.</p>
<p>Since BIO chains typically end in a source/sink BIO it is possible to make this one half of a BIO pair and have all the data processed by the chain under application control.</p>
<p>One typical use of BIO pairs is to place TLS/SSL I/O under application control, this can be used when the application wishes to use a non standard transport for TLS/SSL or the normal socket routines are inappropriate.</p>
<p>Calls to <b>BIO_read_ex()</b> will read data from the buffer or request a retry if no data is available.</p>
<p>Calls to <b>BIO_write_ex()</b> will place data in the buffer or request a retry if the buffer is full.</p>
<p>The standard calls <b>BIO_ctrl_pending()</b> and <b>BIO_ctrl_wpending()</b> can be used to determine the amount of pending data in the read or write buffer.</p>
<p><b>BIO_reset()</b> clears any data in the write buffer.</p>
<p><b>BIO_make_bio_pair()</b> joins two separate BIOs into a connected pair.</p>
<p><b>BIO_destroy_pair()</b> destroys the association between two connected BIOs. Freeing up any half of the pair will automatically destroy the association.</p>
<p><b>BIO_shutdown_wr()</b> is used to close down a BIO <b>b</b>. After this call no further writes on BIO <b>b</b> are allowed (they will return an error). Reads on the other half of the pair will return any pending data or EOF when all pending data has been read.</p>
<p><b>BIO_set_write_buf_size()</b> sets the write buffer size of BIO <b>b</b> to <b>size</b>. If the size is not initialized a default value is used. This is currently 17K, sufficient for a maximum size TLS record.</p>
<p><b>BIO_get_write_buf_size()</b> returns the size of the write buffer.</p>
<p><b>BIO_new_bio_pair()</b> combines the calls to <b>BIO_new()</b>, <b>BIO_make_bio_pair()</b> and <b>BIO_set_write_buf_size()</b> to create a connected pair of BIOs <b>bio1</b>, <b>bio2</b> with write buffer sizes <b>writebuf1</b> and <b>writebuf2</b>. If either size is zero then the default size is used. <b>BIO_new_bio_pair()</b> does not check whether <b>bio1</b> or <b>bio2</b> do point to some other BIO, the values are overwritten, <b>BIO_free()</b> is not called.</p>
<p><b>BIO_get_write_guarantee()</b> and <b>BIO_ctrl_get_write_guarantee()</b> return the maximum length of data that can be currently written to the BIO. Writes larger than this value will return a value from <b>BIO_write_ex()</b> less than the amount requested or if the buffer is full request a retry. <b>BIO_ctrl_get_write_guarantee()</b> is a function whereas <b>BIO_get_write_guarantee()</b> is a macro.</p>
<p><b>BIO_get_read_request()</b> and <b>BIO_ctrl_get_read_request()</b> return the amount of data requested, or the buffer size if it is less, if the last read attempt at the other half of the BIO pair failed due to an empty buffer. This can be used to determine how much data should be written to the BIO so the next read will succeed: this is most useful in TLS/SSL applications where the amount of data read is usually meaningful rather than just a buffer size. After a successful read this call will return zero. It also will return zero once new data has been written satisfying the read request or part of it. Note that <b>BIO_get_read_request()</b> never returns an amount larger than that returned by <b>BIO_get_write_guarantee()</b>.</p>
<p><b>BIO_ctrl_reset_read_request()</b> can also be used to reset the value returned by <b>BIO_get_read_request()</b> to zero.</p> <h3>Non-copying Interface</h3>
<p><b>BIO_nread0()</b>, <b>BIO_nread()</b>, <b>BIO_nwrite0()</b>, and <b>BIO_nwrite()</b> provide a non-copying interface for reading from and writing to BIO pairs. These functions allow direct access to the internal buffer, avoiding the overhead of copying data.</p>
<p><b>BIO_nread0()</b> returns in <b>*buf</b> a pointer to the start of the available data in the peer's write buffer and returns the number of bytes available. This allows reading directly from the buffer without copying. It does not consume the data; a subsequent call to <b>BIO_nread()</b> is needed to advance the buffer position.</p>
<p><b>BIO_nread()</b> is similar to <b>BIO_nread0()</b> but also advances the read position by up to <b>num</b> bytes. The actual number of bytes consumed is returned. The <b>*buf</b> pointer is set to the start of the data that was consumed. Since the data is considered consumed after this call, the pointer returned by <b>BIO_nread()</b> should not be used afterwards unless the caller also controls the writing side. The typical pattern is to call <b>BIO_nread0()</b> first, use the data, and then call <b>BIO_nread()</b> to consume it.</p>
<p><b>BIO_nwrite0()</b> returns in <b>*buf</b> a pointer to the start of the available space in the write buffer and returns the number of bytes that can be written. This allows writing directly to the buffer without copying. It does not commit the data; a subsequent call to <b>BIO_nwrite()</b> is needed to update the buffer length.</p>
<p><b>BIO_nwrite()</b> is similar to <b>BIO_nwrite0()</b> but also commits up to <b>num</b> bytes as written. The actual number of bytes committed is returned. The <b>*buf</b> pointer is set to the start of the region that was committed. <b>BIO_nwrite()</b> should only be called after the data has actually been written to the buffer obtained from <b>BIO_nwrite0()</b>, since committing signals data availability to the reading side.</p>
<p>Note that due to the ring buffer implementation, if wrapping around would be required, <b>BIO_nread0()</b> and <b>BIO_nwrite0()</b> may return less than the total available space. In such cases, a second call may be needed to access the remaining data or space.</p> <h2>NOTES</h2>
<p>Both halves of a BIO pair should be freed. That is even if one half is implicit freed due to a <b>BIO_free_all()</b> or <b>SSL_free()</b> call the other half needs to be freed.</p>
<p>When used in bidirectional applications (such as TLS/SSL) care should be taken to flush any data in the write buffer. This can be done by calling <b>BIO_pending()</b> on the other half of the pair and, if any data is pending, reading it and sending it to the underlying transport. This must be done before any normal processing (such as calling <b>select()</b> ) due to a request and <b>BIO_should_read()</b> being true.</p>
<p>To see why this is important consider a case where a request is sent using <b>BIO_write_ex()</b> and a response read with <b>BIO_read_ex()</b>, this can occur during an TLS/SSL handshake for example. <b>BIO_write_ex()</b> will succeed and place data in the write buffer. <b>BIO_read_ex()</b> will initially fail and <b>BIO_should_read()</b> will be true. If the application then waits for data to be available on the underlying transport before flushing the write buffer it will never succeed because the request was never sent!</p>
<p><b>BIO_eof()</b> is true if no data is in the peer BIO and the peer BIO has been shutdown.</p>
<p><b>BIO_make_bio_pair()</b>, <b>BIO_destroy_bio_pair()</b>, <b>BIO_shutdown_wr()</b>, <b>BIO_set_write_buf_size()</b>, <b>BIO_get_write_buf_size()</b>, <b>BIO_get_write_guarantee()</b>, and <b>BIO_get_read_request()</b> are implemented as macros.</p> <h2>RETURN VALUES</h2>
<p><b>BIO_new_bio_pair()</b> returns 1 on success, with the new BIOs available in <b>bio1</b> and <b>bio2</b>, or 0 on failure, with NULL pointers stored into the locations for <b>bio1</b> and <b>bio2</b>. Check the error stack for more information.</p>
<p>[XXXXX: More return values need to be added here]</p>
<p><b>BIO_nread0()</b> returns the number of bytes available for reading, 0 if the peer has closed and no data remains (EOF), or -1 if no data is currently available (retry may be appropriate). If the BIO is not initialized, -2 is returned.</p>
<p><b>BIO_nwrite0()</b> returns the number of bytes of space available for writing, or -1 if no space is currently available (retry may be appropriate) or the BIO has been closed. If the BIO is not initialized, -2 is returned.</p>
<p><b>BIO_nread()</b> and <b>BIO_nwrite()</b> return the number of bytes consumed or committed respectively, or the same error values as <b>BIO_nread0()</b> and <b>BIO_nwrite0()</b>.</p> <h2>EXAMPLES</h2>
<p>The BIO pair can be used to have full control over the network access of an application. The application can call <b>select()</b> on the socket as required without having to go through the SSL-interface.</p>

<pre> BIO *internal_bio, *network_bio;
 ...
 BIO_new_bio_pair(&amp;internal_bio, 0, &amp;network_bio, 0);
 SSL_set_bio(ssl, internal_bio, internal_bio);
 SSL_operations(); /* e.g. SSL_read and SSL_write */
 ...
 application |   TLS-engine
    |        |
    +----------&gt; SSL_operations()
             |     /\    ||
             |     ||    \/
             |   BIO-pair (internal_bio)
             |   BIO-pair (network_bio)
             |     ||     /\
             |     \/     ||
    +-----------&lt; BIO_operations()
    |        |
    |        |
   socket
  ...
  SSL_free(ssl);                /* implicitly frees internal_bio */
  BIO_free(network_bio);
  ...
</pre>
<p>As the BIO pair will only buffer the data and never directly access the connection, it behaves nonblocking and will return as soon as the write buffer is full or the read buffer is drained. Then the application has to flush the write buffer and/or fill the read buffer.</p>
<p>Use the <b>BIO_ctrl_pending()</b>, to find out whether data is buffered in the BIO and must be transferred to the network. Use <b>BIO_ctrl_get_read_request()</b> to find out, how many bytes must be written into the buffer before the <b>SSL_operation()</b> can successfully be continued.</p>
<p>A typical usage pattern for the non-copying write interface is:</p>

<pre> int ret;
 char *buf;
 ret = BIO_nwrite0(bio, &amp;buf);
 if (ret &gt; 0) {
     /* write up to 'ret' bytes directly to 'buf' */
     memcpy(buf, data, len);
     BIO_nwrite(bio, &amp;buf, len);  /* commit the write */
 }
</pre>
<p>A typical usage pattern for the non-copying read interface is:</p>

<pre> int ret;
 char *buf;
 ret = BIO_nread0(bio, &amp;buf);
 if (ret &gt; 0) {
     /* read up to 'ret' bytes directly from 'buf' */
     process_data(buf, ret);
     BIO_nread(bio, &amp;buf, ret);  /* consume the data */
 }
</pre> <h2>WARNINGS</h2>
<p>As the data is buffered, <b>SSL_operation()</b> may return with an ERROR_SSL_WANT_READ condition, but there is still data in the write buffer. An application must not rely on the error value of <b>SSL_operation()</b> but must assure that the write buffer is always flushed first. Otherwise a deadlock may occur as the peer might be waiting for the data before being able to continue.</p> <h2>SEE ALSO</h2>
<p><b>SSL_set_bio</b>(3), <b>ssl</b>(7), <b>bio</b>(7), <b>BIO_should_retry</b>(3), <b>BIO_read_ex</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2000-2026 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
