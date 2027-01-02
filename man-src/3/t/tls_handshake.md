---
title: "tls_handshake(3)"
name: "tls_handshake"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tls_handshake/"
description: "tls_read, tls_write, tls_handshake, tls_error, tls_close, tls_reset – use a TLS connection"
---

<p><code>tls_read</code>, <code>tls_write</code>, <code>tls_handshake</code>, <code>tls_error</code>, <code>tls_close</code>, <code>tls_reset</code> – use a TLS connection</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tls.h&gt;
ssize_t
tls_read(struct tls *ctx, void *buf, size_t buflen);
ssize_t
tls_write(struct tls *ctx, const void *buf, size_t buflen);
int
tls_handshake(struct tls *ctx);
const char *
tls_error(struct tls *ctx);
int
tls_close(struct tls *ctx);
void
tls_reset(struct tls *ctx);</code></pre><h2>DESCRIPTION</h2>
<p><code>tls_read</code>() reads <var>buflen</var> bytes of data from the socket into <var>buf</var>. It returns the amount of data read.</p>
<p><code>tls_write</code>() writes <var>buflen</var> bytes of data from <var>buf</var> to the socket. It returns the amount of data written.</p>
<p><code>tls_handshake</code>() explicitly performs the TLS handshake. It is only necessary to call this function if you need to guarantee that the handshake has completed, as both <code>tls_read</code>() and <code>tls_write</code>() automatically perform the TLS handshake when necessary.</p>
<p>The <code>tls_error</code>() function may be used to retrieve a string containing more information about the most recent error relating to a context.</p>
<p><code>tls_close</code>() closes a connection after use. Only the TLS layer will be shut down and the caller is responsible for closing the file descriptors, unless the connection was established using tls_connect(3) or tls_connect_servername(3). After closing the connection, <var>ctx</var> can be passed to tls_free(3).</p> <h2>RETURN VALUES</h2>
<p><code>tls_read</code>() and <code>tls_write</code>() return a size on success or -1 on error.</p>
<p><code>tls_handshake</code>() and <code>tls_close</code>() return 0 on success or -1 on error.</p>
<p>The <code>tls_read</code>(), <code>tls_write</code>(), <code>tls_handshake</code>(), and <code>tls_close</code>() functions also have two special return values:</p>
 <dl> 
<dt><code>TLS_WANT_POLLIN</code></dt> 
<dd>The underlying read file descriptor needs to be readable in order to continue.</dd> 
<dt><code>TLS_WANT_POLLOUT</code></dt> 
<dd>The underlying write file descriptor needs to be writeable in order to continue.</dd>
</dl> <p>In the case of blocking file descriptors, the same function call should be repeated immediately. In the case of non-blocking file descriptors, the same function call should be repeated when the required condition has been met.</p>
<p>Callers of these functions cannot rely on the value of the global <var>errno</var>. To prevent mishandling of error conditions, <code>tls_read</code>(), <code>tls_write</code>(), <code>tls_handshake</code>(), and <code>tls_close</code>() all explicitly clear <var>errno</var>.</p>
<p><code>tls_error</code>() returns <code>NULL</code> if no error occurred with <var>ctx</var> during or since the last call to <code>tls_handshake</code>(), <code>tls_read</code>(), <code>tls_write</code>(), <code>tls_close</code>(), or <code>tls_reset</code>() involving <var>ctx</var>, or if memory allocation failed while trying to assemble the string describing the most recent error related to <var>ctx</var>.</p> <h2>EXAMPLES</h2>
<p>The following example demonstrates how to handle TLS writes on a blocking file descriptor:</p> <pre>...
while (len &gt; 0) {
	ssize_t ret;

	ret = tls_write(ctx, buf, len);
	if (ret == TLS_WANT_POLLIN || ret == TLS_WANT_POLLOUT)
		continue;
	if (ret == -1)
		errx(1, &quot;tls_write: %s&quot;, tls_error(ctx));
	buf += ret;
	len -= ret;
}
...</pre> <p>The following example demonstrates how to handle TLS writes on a non-blocking file descriptor using <a href="/docs/linux/man/2-poll/">poll</a>(2):</p> <pre>...
pfd[0].fd = fd;
pfd[0].events = POLLIN|POLLOUT;
while (len &gt; 0) {
	nready = poll(pfd, 1, 0);
	if (nready == -1)
		err(1, &quot;poll&quot;);
	if ((pfd[0].revents &amp; (POLLERR|POLLNVAL)))
		errx(1, &quot;bad fd %d&quot;, pfd[0].fd);
	if ((pfd[0].revents &amp; (pfd[0].events|POLLHUP))) {
		ssize_t ret;

		ret = tls_write(ctx, buf, len);
		if (ret == TLS_WANT_POLLIN)
			pfd[0].events = POLLIN;
		else if (ret == TLS_WANT_POLLOUT)
			pfd[0].events = POLLOUT;
		else if (ret == -1)
			errx(1, &quot;tls_write: %s&quot;, tls_error(ctx));
		else {
			buf += ret;
			len -= ret;
		}
	}
}
...</pre> <h2>SEE ALSO</h2>
<p>tls_accept_socket(3), tls_configure(3), tls_conn_version(3), tls_connect(3), tls_init(3), tls_ocsp_process_response(3)</p> <h2>HISTORY</h2>
<p><code>tls_read</code>(), <code>tls_write</code>(), <code>tls_error</code>(), <code>tls_close</code>(), and <code>tls_reset</code>() appeared in OpenBSD 5.6 and got their final names in OpenBSD 5.7.</p>
<p><code>tls_handshake</code>() appeared in OpenBSD 5.9.</p> <h2>AUTHORS</h2>
<p>Joel Sing &lt;<a href="mailto:jsing@openbsd.org">jsing@openbsd.org</a>&gt; with contributions from <br/> Bob Beck &lt;<a href="mailto:beck@openbsd.org">beck@openbsd.org</a>&gt;</p> <h2>CAVEATS</h2>
<p>The function <code>tls_error</code>() returns an internal pointer. It must not be freed by the application, or a double free error will occur. The pointer will become invalid when the next error occurs with <var>ctx</var>. Consequently, if the application may need the message at a later time, it has to copy the string before calling the next <b>libtls</b> function involving <var>ctx</var>, or a segmentation fault or read access to unintended data is the likely result.</p>
