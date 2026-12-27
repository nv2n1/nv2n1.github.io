---
title: "ne_ssl_check_certificate(3)"
name: "ne_ssl_check_certificate"
section: "3"
letter: "n"
url: "/docs/linux/man/3-ne_ssl_check_certificate/"
description: "ne_sock_handshake, ne_sock_sessid, ne_sock_cipher, ne_sock_getproto, ne_sock_getcert, ne_ssl_check_certificate – SSL socket functions"
---

<p>ne_sock_handshake, ne_sock_sessid, ne_sock_cipher, ne_sock_getproto, ne_sock_getcert, ne_ssl_check_certificate – SSL socket functions</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ne_socket.h&gt;
int ne_sock_handshake(ne_socket *sock, ne_ssl_context *ctx, const char *hostname, unsigned int flags);
int ne_sock_sessid(ne_socket *sock, unsigned char *buf, size_t *buflen);
char *ne_sock_cipher(ne_socket *sock);
enum ne_ssl_protocol ne_sock_getproto(ne_socket *sock);
ne_ssl_certificate *ne_sock_getcert(ne_socket *sock, ne_ssl_context *ctx);
int ne_ssl_check_certificate(ne_ssl_context *ctx, ne_socket *sock, const char *hostname, const ne_inet_addr *address, const ne_ssl_certificate *cert, unsigned int flags, int *failures);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>ne_sock_handshake</b> function initiates an SSL handshake on socket <i>sock</i> using SSL context <i>ctx</i>. If <i>hostname</i> is non-NULL, it is used as the Server Name Indication (SNI) hint. The <i>flags</i> parameter must be zero.</p>
<p>The <b>ne_sock_sessid</b> function retrieves the session ID of the current SSL session. If <i>buf</i> is non-NULL, on success, copies at most *buflen bytes to <i>buf</i> and sets *buflen to the exact number of bytes copied. If <i>buf</i> is NULL, on success, sets *buflen to the length of the session ID.</p>
<p>The <b>ne_sock_cipher</b> function returns a human-readable name of the SSL/TLS cipher used for the connection, or NULL if none. The format of this string is not intended to be fixed or parseable, but is informational only. The return value is a NUL-terminated malloc-allocated string which must be freed by the caller.</p>
<p>The <b>ne_sock_getproto</b> function returns the SSL/TLS protocol version used for socket <i>sock</i>, or <b>NE_SSL_PROTO_UNSPEC</b> if SSL/TLS is not in use for the socket.</p>
<p>The <b>ne_sock_getcert</b> function returns the server certificate for the socket.</p>
<p>The <b>ne_ssl_check_certificate</b> function checks the identity of a server certificate against the hostname or address used to establish the connection, following rules specified by <b>RFC 2818</b>[1] and <b>RFC 3280</b>[2]. Either <i>hostname</i> or <i>address</i> can be non-NULL; whichever was used to identify the server when establishing the SSL connection. If both are NULL, matching will fail but the *identity output parameter will still be set. The <i>flags</i> parameter must be zero. If verification fails, the failure reasons are stored in *failures as a binary OR of <b>NE_SSL_*</b> values.</p> <h2>RETURN VALUE</h2>
<p><b>ne_sock_handshake</b> returns zero on success, or non-zero on error.</p>
<p><b>ne_sock_sessid</b> returns zero on success, or non-zero on error.</p>
<p><b>ne_sock_cipher</b> returns a malloc-allocated string on success which must be freed by the caller, or NULL if no cipher is in use.</p>
<p><b>ne_sock_getproto</b> returns the SSL/TLS protocol version, or <b>NE_SSL_PROTO_UNSPEC</b>.</p>
<p><b>ne_sock_getcert</b> returns the server certificate, or NULL on error.</p>
<p><b>ne_ssl_check_certificate</b> returns zero if the identity matches, 1 if the identity does not match, or less than zero if the certificate had no identity.</p> <h2>HISTORY</h2>
<p><b>ne_sock_getproto</b> is available in neon 0.34.0 and later. <b>ne_sock_handshake</b> and <b>ne_sock_getcert</b> are available in neon 0.37.0 and later.</p> <h2>SEE ALSO</h2>
<p><b>ne_ssl_context_create</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2026 Joe Orton</p> <h2>REFERENCES</h2>
<dl> 
<dt> 1.</dt> 
<dd>RFC 2818</dd>
</dl>
<p>https://www.rfc-editor.org/rfc/rfc2818</p>
<dl> 
<dt> 2.</dt> 
<dd>RFC 3280</dd>
</dl>
<p>https://www.rfc-editor.org/rfc/rfc3280</p>
