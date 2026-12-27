---
title: "BIO_get_fd(3)"
name: "bio_get_fd"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio_get_fd/"
description: "BIO_s_fd, BIO_set_fd, BIO_get_fd, BIO_new_fd – file descriptor BIO"
---

<p>BIO_s_fd, BIO_set_fd, BIO_get_fd, BIO_new_fd – file descriptor BIO</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/bio.h&gt;
 const BIO_METHOD *BIO_s_fd(void);
 int BIO_set_fd(BIO *b, int fd, int c);
 int BIO_get_fd(BIO *b, int *c);
 BIO *BIO_new_fd(int fd, int close_flag);</code></pre><h2>DESCRIPTION</h2>
<p><b>BIO_s_fd()</b> returns the file descriptor BIO method. This is a wrapper round the platforms file descriptor routines such as <b>read()</b> and <b>write()</b>.</p>
<p><b>BIO_read_ex()</b> and <b>BIO_write_ex()</b> read or write the underlying descriptor. <b>BIO_puts()</b> is supported but <b>BIO_gets()</b> is not.</p>
<p>If the close flag is set then <b>close()</b> is called on the underlying file descriptor when the BIO is freed.</p>
<p><b>BIO_reset()</b> attempts to change the file pointer to the start of file such as by using <b>lseek(fd, 0, 0)</b>.</p>
<p><b>BIO_seek()</b> sets the file pointer to position <b>ofs</b> from start of file such as by using <b>lseek(fd, ofs, 0)</b>.</p>
<p><b>BIO_tell()</b> returns the current file position such as by calling <b>lseek(fd, 0, 1)</b>.</p>
<p><b>BIO_set_fd()</b> sets the file descriptor of BIO <b>b</b> to <b>fd</b> and the close flag to <b>c</b>.</p>
<p><b>BIO_get_fd()</b> places the file descriptor of BIO <b>b</b> in <b>c</b> if it is not NULL. It also returns the file descriptor.</p>
<p><b>BIO_new_fd()</b> returns a file descriptor BIO using <b>fd</b> and <b>close_flag</b>.</p> <h2>NOTES</h2>
<p>The behaviour of <b>BIO_read_ex()</b> and <b>BIO_write_ex()</b> depends on the behavior of the platforms <b>read()</b> and <b>write()</b> calls on the descriptor. If the underlying file descriptor is in a non blocking mode then the BIO will behave in the manner described in the <b>BIO_read_ex</b>(3) and <b>BIO_should_retry</b>(3) manual pages.</p>
<p>File descriptor BIOs should not be used for socket I/O. Use socket BIOs instead.</p>
<p><b>BIO_set_fd()</b> and <b>BIO_get_fd()</b> are implemented as macros.</p> <h2>RETURN VALUES</h2>
<p><b>BIO_s_fd()</b> returns the file descriptor BIO method.</p>
<p><b>BIO_set_fd()</b> returns 1 on success or &lt;=0 for failure.</p>
<p><b>BIO_get_fd()</b> returns the file descriptor or -1 if the BIO has not been initialized. It also returns zero and negative values if other error occurs.</p>
<p><b>BIO_new_fd()</b> returns the newly allocated BIO or NULL is an error occurred.</p> <h2>EXAMPLES</h2>
<p>This is a file descriptor BIO version of &quot;Hello World&quot;:</p>

<pre> BIO *out;
 out = BIO_new_fd(fileno(stdout), BIO_NOCLOSE);
 BIO_printf(out, &quot;Hello World\n&quot;);
 BIO_free(out);
</pre> <h2>SEE ALSO</h2>
<p><b>BIO_seek</b>(3), <b>BIO_tell</b>(3), <b>BIO_reset</b>(3), <b>BIO_read_ex</b>(3), <b>BIO_write_ex</b>(3), <b>BIO_puts</b>(3), <b>BIO_gets</b>(3), <b>BIO_printf</b>(3), <b>BIO_set_close</b>(3), <b>BIO_get_close</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2000-2021 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
