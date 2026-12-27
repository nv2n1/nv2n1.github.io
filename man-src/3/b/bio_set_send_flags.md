---
title: "BIO_set_send_flags(3)"
name: "bio_set_send_flags"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio_set_send_flags/"
description: "BIO_s_socket, BIO_new_socket, BIO_set_send_flags – socket BIO"
---

<p>BIO_s_socket, BIO_new_socket, BIO_set_send_flags – socket BIO</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/bio.h&gt;
 const BIO_METHOD *BIO_s_socket(void);
 BIO *BIO_new_socket(int sock, int close_flag);
 long BIO_set_send_flags(BIO *b, int flags);</code></pre><h2>DESCRIPTION</h2>
<p><b>BIO_s_socket()</b> returns the socket BIO method. This is a wrapper round the platform's socket routines.</p>
<p><b>BIO_read_ex()</b> and <b>BIO_write_ex()</b> read or write the underlying socket. <b>BIO_puts()</b> is supported but <b>BIO_gets()</b> is not.</p>
<p>If the close flag is set then the socket is shut down and closed when the BIO is freed.</p>
<p><b>BIO_new_socket()</b> returns a socket BIO using <b>sock</b> and <b>close_flag</b>.</p>
<p><b>BIO_set_send_flags()</b> sets flags passed to <b>send()</b>, <b>sendto()</b> and <b>sendmsg()</b>. The set of available flags is platform-dependent. The main intention is to allow setting the MSG_NOSIGNAL flag to avoid a crash on receiving the SIGPIPE signal.</p> <h2>NOTES</h2>
<p>Socket BIOs also support any relevant functionality of file descriptor BIOs.</p>
<p>The reason for having separate file descriptor and socket BIOs is that on some platforms sockets are not file descriptors and use distinct I/O routines, Windows is one such platform. Any code mixing the two will not work on all platforms.</p> <h2>RETURN VALUES</h2>
<p><b>BIO_s_socket()</b> returns the socket BIO method.</p>
<p><b>BIO_new_socket()</b> returns the newly allocated BIO or NULL is an error occurred.</p>
<p><b>BIO_set_send_flags()</b> returns 1 on success, 0 on errors.</p> <h2>HISTORY</h2>
<p><b>BIO_set_send_flags()</b> was added in OpenSSL 4.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2000-2026 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
