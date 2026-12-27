---
title: "BIO_set_ssl_renegotiate_timeout(3)"
name: "bio_set_ssl_renegotiate_timeout"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio_set_ssl_renegotiate_timeout/"
description: "BIO_do_handshake, BIO_f_ssl, BIO_set_ssl, BIO_get_ssl, BIO_set_ssl_mode, BIO_set_ssl_renegotiate_bytes, BIO_get_num_renegotiates, BIO_set_ssl_renegotiate_timeout, BIO_new_ssl, BIO_new_ssl_connect, BIO_new_buffer_ssl_connect, BIO_ssl_copy_session_id, BIO_ssl_shutdown – SSL BIO"
---

<p>BIO_do_handshake, BIO_f_ssl, BIO_set_ssl, BIO_get_ssl, BIO_set_ssl_mode, BIO_set_ssl_renegotiate_bytes, BIO_get_num_renegotiates, BIO_set_ssl_renegotiate_timeout, BIO_new_ssl, BIO_new_ssl_connect, BIO_new_buffer_ssl_connect, BIO_ssl_copy_session_id, BIO_ssl_shutdown - SSL BIO</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/bio.h&gt;
 #include &lt;openssl/ssl.h&gt;
 const BIO_METHOD *BIO_f_ssl(void);
 long BIO_set_ssl(BIO *b, SSL *ssl, long c);
 long BIO_get_ssl(BIO *b, SSL **sslp);
 long BIO_set_ssl_mode(BIO *b, long client);
 long BIO_set_ssl_renegotiate_bytes(BIO *b, long num);
 long BIO_set_ssl_renegotiate_timeout(BIO *b, long seconds);
 long BIO_get_num_renegotiates(BIO *b);
 BIO *BIO_new_ssl(SSL_CTX *ctx, int client);
 BIO *BIO_new_ssl_connect(SSL_CTX *ctx);
 BIO *BIO_new_buffer_ssl_connect(SSL_CTX *ctx);
 int BIO_ssl_copy_session_id(BIO *to, BIO *from);
 void BIO_ssl_shutdown(BIO *bio);
 long BIO_do_handshake(BIO *b);</code></pre><h2>DESCRIPTION</h2>
<p><b>BIO_f_ssl()</b> returns the SSL BIO method. This is a filter BIO which is a wrapper round the OpenSSL SSL routines adding a BIO &quot;flavour&quot; to SSL I/O.</p>
<p>I/O performed on an SSL BIO communicates using the SSL protocol with the SSLs read and write BIOs. If an SSL connection is not established then an attempt is made to establish one on the first I/O call.</p>
<p>If a BIO is appended to an SSL BIO using <b>BIO_push()</b> it is automatically used as the SSL BIOs read and write BIOs.</p>
<p>Calling <b>BIO_reset()</b> on an SSL BIO closes down any current SSL connection by calling <b>SSL_shutdown()</b>. <b>BIO_reset()</b> is then sent to the next BIO in the chain: this will typically disconnect the underlying transport. The SSL BIO is then reset to the initial accept or connect state.</p>
<p>If the close flag is set when an SSL BIO is freed then the internal SSL structure is also freed using <b>SSL_free()</b>.</p>
<p><b>BIO_set_ssl()</b> sets the internal SSL pointer of SSL BIO <b>b</b> to <b>ssl</b> using the close flag <b>c</b>.</p>
<p><b>BIO_get_ssl()</b> retrieves the SSL pointer of SSL BIO <b>b</b>, it can then be manipulated using the standard SSL library functions.</p>
<p><b>BIO_set_ssl_mode()</b> sets the SSL BIO mode to <b>client</b>. If <b>client</b> is 1 client mode is set. If <b>client</b> is 0 server mode is set.</p>
<p><b>BIO_set_ssl_renegotiate_bytes()</b> sets the renegotiate byte count of SSL BIO <b>b</b> to <b>num</b>. When set after every <b>num</b> bytes of I/O (read and write) the SSL session is automatically renegotiated. <b>num</b> must be at least 512 bytes.</p>
<p><b>BIO_set_ssl_renegotiate_timeout()</b> sets the renegotiate timeout of SSL BIO <b>b</b> to <b>seconds</b>. When the renegotiate timeout elapses the session is automatically renegotiated.</p>
<p><b>BIO_get_num_renegotiates()</b> returns the total number of session renegotiations due to I/O or timeout of SSL BIO <b>b</b>.</p>
<p><b>BIO_new_ssl()</b> allocates an SSL BIO using SSL_CTX <b>ctx</b> and using client mode if <b>client</b> is non zero.</p>
<p><b>BIO_new_ssl_connect()</b> creates a new BIO chain consisting of an SSL BIO (using <b>ctx</b>) followed by a connect BIO.</p>
<p><b>BIO_new_buffer_ssl_connect()</b> creates a new BIO chain consisting of a buffering BIO, an SSL BIO (using <b>ctx</b>), and a connect BIO.</p>
<p><b>BIO_ssl_copy_session_id()</b> copies an SSL session id between BIO chains <b>from</b> and <b>to</b>. It does this by locating the SSL BIOs in each chain and calling <b>SSL_copy_session_id()</b> on the internal SSL pointer.</p>
<p><b>BIO_ssl_shutdown()</b> closes down an SSL connection on BIO chain <b>bio</b>. It does this by locating the SSL BIO in the chain and calling <b>SSL_shutdown()</b> on its internal SSL pointer.</p>
<p><b>BIO_do_handshake()</b> attempts to complete an SSL handshake on the supplied BIO and establish the SSL connection. For non-SSL BIOs the connection is done typically at TCP level. If domain name resolution yields multiple IP addresses all of them are tried after <b>connect()</b> failures. The function returns 1 if the connection was established successfully. A zero or negative value is returned if the connection could not be established. The call <b>BIO_should_retry()</b> should be used for nonblocking connect BIOs to determine if the call should be retried. If a connection has already been established this call has no effect.</p> <h2>NOTES</h2>
<p>SSL BIOs are exceptional in that if the underlying transport is non blocking they can still request a retry in exceptional circumstances. Specifically this will happen if a session renegotiation takes place during a <b>BIO_read_ex()</b> operation, one case where this happens is when step up occurs.</p>
<p>The SSL flag SSL_AUTO_RETRY can be set to disable this behaviour. That is when this flag is set an SSL BIO using a blocking transport will never request a retry.</p>
<p>Since unknown <b>BIO_ctrl()</b> operations are sent through filter BIOs the servers name and port can be set using <b>BIO_set_host()</b> on the BIO returned by <b>BIO_new_ssl_connect()</b> without having to locate the connect BIO first.</p>
<p>Applications do not have to call <b>BIO_do_handshake()</b> but may wish to do so to separate the handshake process from other I/O processing.</p>
<p><b>BIO_set_ssl()</b>, <b>BIO_get_ssl()</b>, <b>BIO_set_ssl_mode()</b>, <b>BIO_set_ssl_renegotiate_bytes()</b>, <b>BIO_set_ssl_renegotiate_timeout()</b>, <b>BIO_get_num_renegotiates()</b>, and <b>BIO_do_handshake()</b> are implemented as macros.</p>
<p><b>BIO_ssl_copy_session_id()</b> is not currently supported on QUIC SSL objects and fails if called on such an object.</p> <h2>RETURN VALUES</h2>
<p><b>BIO_f_ssl()</b> returns the SSL <b>BIO_METHOD</b> structure.</p>
<p><b>BIO_set_ssl()</b>, <b>BIO_get_ssl()</b>, <b>BIO_set_ssl_mode()</b>, <b>BIO_set_ssl_renegotiate_bytes()</b>, <b>BIO_set_ssl_renegotiate_timeout()</b> and <b>BIO_get_num_renegotiates()</b> return 1 on success or a value which is less than or equal to 0 if an error occurred.</p>
<p><b>BIO_new_ssl()</b>, <b>BIO_new_ssl_connect()</b> and <b>BIO_new_buffer_ssl_connect()</b> return a valid <b>BIO</b> structure on success or <b>NULL</b> if an error occurred.</p>
<p><b>BIO_ssl_copy_session_id()</b> returns 1 on success or 0 on error, or if called on a QUIC SSL object.</p>
<p><b>BIO_do_handshake()</b> returns 1 if the connection was established successfully. A zero or negative value is returned if the connection could not be established.</p> <h2>EXAMPLES</h2>
<p>This SSL/TLS client example attempts to retrieve a page from an SSL/TLS web server. The I/O routines are identical to those of the unencrypted example in <b>BIO_s_connect</b>(3).</p>

<pre> BIO *sbio, *out;
 int len;
 char tmpbuf[1024];
 SSL_CTX *ctx;
 SSL *ssl;
 /* XXX Seed the PRNG if needed. */
 ctx = SSL_CTX_new(TLS_client_method());
 /* XXX Set verify paths and mode here. */
 sbio = BIO_new_ssl_connect(ctx);
 BIO_get_ssl(sbio, &amp;ssl);
 if (ssl == NULL) {
     fprintf(stderr, &quot;Can't locate SSL pointer\n&quot;);
     ERR_print_errors_fp(stderr);
     exit(1);
 }
 /* XXX We might want to do other things with ssl here */
 /* An empty host part means the loopback address */
 BIO_set_conn_hostname(sbio, &quot;:https&quot;);
 out = BIO_new_fp(stdout, BIO_NOCLOSE);
 if (BIO_do_connect(sbio) &lt;= 0) {
     fprintf(stderr, &quot;Error connecting to server\n&quot;);
     ERR_print_errors_fp(stderr);
     exit(1);
 }
 /* XXX Could examine ssl here to get connection info */
 BIO_puts(sbio, &quot;GET / HTTP/1.0\n\n&quot;);
 for (;;) {
     len = BIO_read(sbio, tmpbuf, 1024);
     if (len &lt;= 0)
         break;
     BIO_write(out, tmpbuf, len);
 }
 BIO_free_all(sbio);
 BIO_free(out);
</pre>
<p>Here is a simple server example. It makes use of a buffering BIO to allow lines to be read from the SSL BIO using BIO_gets. It creates a pseudo web page containing the actual request from a client and also echoes the request to standard output.</p>

<pre> BIO *sbio, *bbio, *acpt, *out;
 int len;
 char tmpbuf[1024];
 SSL_CTX *ctx;
 SSL *ssl;
 /* XXX Seed the PRNG if needed. */
 ctx = SSL_CTX_new(TLS_server_method());
 if (!SSL_CTX_use_certificate_file(ctx, &quot;server.pem&quot;, SSL_FILETYPE_PEM)
         || !SSL_CTX_use_PrivateKey_file(ctx, &quot;server.pem&quot;, SSL_FILETYPE_PEM)
         || !SSL_CTX_check_private_key(ctx)) {
     fprintf(stderr, &quot;Error setting up SSL_CTX\n&quot;);
     ERR_print_errors_fp(stderr);
     exit(1);
 }
 /* XXX Other things like set verify locations, EDH temp callbacks. */
 /* New SSL BIO setup as server */
 sbio = BIO_new_ssl(ctx, 0);
 BIO_get_ssl(sbio, &amp;ssl);
 if (ssl == NULL) {
     fprintf(stderr, &quot;Can't locate SSL pointer\n&quot;);
     ERR_print_errors_fp(stderr);
     exit(1);
 }
 bbio = BIO_new(BIO_f_buffer());
 sbio = BIO_push(bbio, sbio);
 acpt = BIO_new_accept(&quot;4433&quot;);
 /*
  * By doing this when a new connection is established
  * we automatically have sbio inserted into it. The
  * BIO chain is now 'swallowed' by the accept BIO and
  * will be freed when the accept BIO is freed.
  */
 BIO_set_accept_bios(acpt, sbio);
 out = BIO_new_fp(stdout, BIO_NOCLOSE);
 /* First call to BIO_do_accept() sets up accept BIO */
 if (BIO_do_accept(acpt) &lt;= 0) {
     fprintf(stderr, &quot;Error setting up accept BIO\n&quot;);
     ERR_print_errors_fp(stderr);
     exit(1);
 }
</pre>
<p>/* Second call to <b>BIO_do_accept()</b> waits for incoming connection */ <br/> if (BIO_do_accept(acpt) &lt;= 0) { <br/> fprintf(stderr, &quot;Error accepting connection\n&quot;); <br/> ERR_print_errors_fp(stderr); <br/> <b><a href="/docs/linux/man/1-exit/">exit</a></b>(1); <br/> }</p>

<pre> /* We only want one connection so remove and free accept BIO */
 sbio = BIO_pop(acpt);
 BIO_free_all(acpt);
 if (BIO_do_handshake(sbio) &lt;= 0) {
     fprintf(stderr, &quot;Error in SSL handshake\n&quot;);
     ERR_print_errors_fp(stderr);
     exit(1);
 }
 BIO_puts(sbio, &quot;HTTP/1.0 200 OK\r\nContent-type: text/plain\r\n\r\n&quot;);
 BIO_puts(sbio, &quot;\r\nConnection Established\r\nRequest headers:\r\n&quot;);
 BIO_puts(sbio, &quot;--------------------------------------------------\r\n&quot;);
 for (;;) {
     len = BIO_gets(sbio, tmpbuf, 1024);
     if (len &lt;= 0)
         break;
     BIO_write(sbio, tmpbuf, len);
     BIO_write(out, tmpbuf, len);
     /* Look for blank line signifying end of headers*/
     if (tmpbuf[0] == '\r' || tmpbuf[0] == '\n')
         break;
 }
 BIO_puts(sbio, &quot;--------------------------------------------------\r\n&quot;);
 BIO_puts(sbio, &quot;\r\n&quot;);
 BIO_flush(sbio);
 BIO_free_all(sbio);
</pre> <h2>HISTORY</h2>
<p>In OpenSSL before 1.0.0 the <b>BIO_pop()</b> call was handled incorrectly, the I/O BIO reference count was incorrectly incremented (instead of decremented) and dissociated with the SSL BIO even if the SSL BIO was not explicitly being popped (e.g. a pop higher up the chain). Applications which included workarounds for this bug (e.g. freeing BIOs more than once) should be modified to handle this fix or they may free up an already freed BIO.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2000-2023 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
