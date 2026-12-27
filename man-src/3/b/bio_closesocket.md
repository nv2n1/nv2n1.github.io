---
title: "BIO_closesocket(3)"
name: "bio_closesocket"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio_closesocket/"
description: "BIO_socket, BIO_bind, BIO_connect, BIO_listen, BIO_accept_ex, BIO_closesocket – BIO socket communication setup routines"
---

<p>BIO_socket, BIO_bind, BIO_connect, BIO_listen, BIO_accept_ex, BIO_closesocket – BIO socket communication setup routines</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/bio.h&gt;
 int BIO_socket(int domain, int socktype, int protocol, int options);
 int BIO_bind(int sock, const BIO_ADDR *addr, int options);
 int BIO_connect(int sock, const BIO_ADDR *addr, int options);
 int BIO_listen(int sock, const BIO_ADDR *addr, int options);
 int BIO_accept_ex(int accept_sock, BIO_ADDR *peer, int options);
 int BIO_closesocket(int sock);</code></pre><h2>DESCRIPTION</h2>
<p><b>BIO_socket()</b> creates a socket in the domain <b>domain</b>, of type <b>socktype</b> and <b>protocol</b>. Socket <b>options</b> are currently unused, but is present for future use.</p>
<p><b>BIO_bind()</b> binds the source address and service to a socket and may be useful before calling <b>BIO_connect()</b>. The options may include <b>BIO_SOCK_REUSEADDR</b>, which is described in &quot;FLAGS&quot; below.</p>
<p><b>BIO_connect()</b> connects <b>sock</b> to the address and service given by <b>addr</b>. Connection <b>options</b> may be zero or any combination of <b>BIO_SOCK_KEEPALIVE</b>, <b>BIO_SOCK_NONBLOCK</b> and <b>BIO_SOCK_NODELAY</b>. The flags are described in &quot;FLAGS&quot; below.</p>
<p><b>BIO_listen()</b> has <b>sock</b> start listening on the address and service given by <b>addr</b>. Connection <b>options</b> may be zero or any combination of <b>BIO_SOCK_KEEPALIVE</b>, <b>BIO_SOCK_NONBLOCK</b>, <b>BIO_SOCK_NODELAY</b>, <b>BIO_SOCK_REUSEADDR</b> and <b>BIO_SOCK_V6_ONLY</b>. The flags are described in &quot;FLAGS&quot; below.</p>
<p><b>BIO_accept_ex()</b> waits for an incoming connections on the given socket <b>accept_sock</b>. When it gets a connection, the address and port of the peer gets stored in <b>peer</b> if that one is non-NULL. Accept <b>options</b> may be zero or <b>BIO_SOCK_NONBLOCK</b>, and is applied on the accepted socket. The flags are described in &quot;FLAGS&quot; below.</p>
<p><b>BIO_closesocket()</b> closes <b>sock</b>.</p> <h2>FLAGS</h2>
<dl> 
<dt>BIO_SOCK_KEEPALIVE</dt> 
<dd>Enables regular sending of keep-alive messages.</dd> 
<dt>BIO_SOCK_NONBLOCK</dt> 
<dd>Sets the socket to nonblocking mode.</dd> 
<dt>BIO_SOCK_NODELAY</dt> 
<dd>Corresponds to <b>TCP_NODELAY</b>, and disables the Nagle algorithm. With this set, any data will be sent as soon as possible instead of being buffered until there's enough for the socket to send out in one go.</dd> 
<dt>BIO_SOCK_REUSEADDR</dt> 
<dd>Try to reuse the address and port combination for a recently closed port.</dd> 
<dt>BIO_SOCK_V6_ONLY</dt> 
<dd>When creating an IPv6 socket, make it only listen for IPv6 addresses and not IPv4 addresses mapped to IPv6.</dd> 
<dt>BIO_SOCK_TFO</dt> 
<dd>Enables TCP Fast Open on the socket. Uses appropriate APIs on supported operating systems, including Linux, macOS and FreeBSD. Can be used with <b>BIO_connect()</b>, <b>BIO_set_conn_mode()</b>, <b>BIO_set_bind_mode()</b>, and <b>BIO_listen()</b>. On Linux kernels before 4.14, use <b>BIO_set_conn_address()</b> to specify the peer address before starting the TLS handshake.</dd>
</dl>
<p>These flags are bit flags, so they are to be combined with the &quot;|&quot; operator, for example:</p>

<pre> BIO_connect(sock, addr, BIO_SOCK_KEEPALIVE | BIO_SOCK_NONBLOCK);
</pre> <h2>RETURN VALUES</h2>
<p><b>BIO_socket()</b> returns the socket number on success or <b>INVALID_SOCKET</b> (-1) on error. When an error has occurred, the OpenSSL error stack will hold the error data and errno has the system error.</p>
<p><b>BIO_bind()</b>, <b>BIO_connect()</b> and <b>BIO_listen()</b> return 1 on success or 0 on error. When an error has occurred, the OpenSSL error stack will hold the error data and errno has the system error.</p>
<p><b>BIO_accept_ex()</b> returns the accepted socket on success or <b>INVALID_SOCKET</b> (-1) on error. When an error has occurred, the OpenSSL error stack will hold the error data and errno has the system error.</p> <h2>SEE ALSO</h2>
<p><b>BIO_ADDR</b>(3)</p> <h2>HISTORY</h2>
<p><b>BIO_gethostname()</b>, <b>BIO_get_port()</b>, <b>BIO_get_host_ip()</b>, <b>BIO_get_accept_socket()</b> and <b>BIO_accept()</b> were deprecated in OpenSSL 1.1.0. Use the functions described above instead.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2016-2022 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
