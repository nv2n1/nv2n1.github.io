---
title: "BIO_dgram_detect_peer_addr(3)"
name: "bio_dgram_detect_peer_addr"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio_dgram_detect_peer_addr/"
description: "BIO_s_datagram, BIO_new_dgram, BIO_ctrl_dgram_connect, BIO_ctrl_set_connected, BIO_dgram_recv_timedout, BIO_dgram_send_timedout, BIO_dgram_get_peer, BIO_dgram_set_peer, BIO_dgram_detect_peer_addr, BIO_dgram_get_mtu_overhead – Network BIO with datagram semantics"
---

<p>BIO_s_datagram, BIO_new_dgram, BIO_ctrl_dgram_connect, BIO_ctrl_set_connected, BIO_dgram_recv_timedout, BIO_dgram_send_timedout, BIO_dgram_get_peer, BIO_dgram_set_peer, BIO_dgram_detect_peer_addr, BIO_dgram_get_mtu_overhead - Network BIO with datagram semantics</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/bio.h&gt;
 BIO_METHOD *BIO_s_datagram(void);
 BIO *BIO_new_dgram(int fd, int close_flag);
 int BIO_ctrl_dgram_connect(BIO *bio, const BIO_ADDR *peer);
 int BIO_ctrl_set_connected(BIO *bio, const BIO_ADDR *peer);
 int BIO_dgram_recv_timedout(BIO *bio);
 int BIO_dgram_send_timedout(BIO *bio);
 int BIO_dgram_get_peer(BIO *bio, BIO_ADDR *peer);
 int BIO_dgram_set_peer(BIO *bio, const BIO_ADDR *peer);
 int BIO_dgram_get_mtu_overhead(BIO *bio);
 int BIO_dgram_detect_peer_addr(BIO *bio, BIO_ADDR *peer);</code></pre><h2>DESCRIPTION</h2>
<p><b>BIO_s_datagram()</b> is a BIO implementation designed for use with network sockets which provide datagram semantics, such as UDP sockets. It is suitable for use with DTLSv1 or QUIC.</p>
<p>Because <b>BIO_s_datagram()</b> has datagram semantics, a single <b>BIO_write()</b> call sends a single datagram and a single <b>BIO_read()</b> call receives a single datagram. If the size of the buffer passed to <b>BIO_read()</b> is inadequate, the datagram is silently truncated.</p>
<p>For a memory-based BIO which provides datagram semantics identical to those of <b>BIO_s_datagram()</b>, see <b>BIO_s_dgram_pair</b>(3).</p>
<p>This BIO supports the <b>BIO_sendmmsg</b>(3) and <b>BIO_recvmmsg</b>(3) functions.</p>
<p>When using <b>BIO_s_datagram()</b>, it is important to note that:</p>
<ul> <li>This BIO can be used with either a connected or unconnected network socket. A connected socket is a network socket which has had <b>BIO_connect</b>(3) or a similar OS-specific function called on it. Such a socket can only receive datagrams from the specified peer. Any other socket is an unconnected socket and can receive datagrams from any host.</li> <li>Despite their naming, neither <b>BIO_ctrl_dgram_connect()</b> nor <b>BIO_ctrl_set_connected()</b> cause a socket to become connected. These controls are provided to indicate to the BIO how the underlying socket is configured and how it is to be used; see below.</li> <li>Use of <b>BIO_s_datagram()</b> with an unconnected network socket is hazardous because any successful call to <b>BIO_read()</b> results in the peer address used for any subsequent call to <b>BIO_write()</b> being set to the source address of the datagram received by that call to <b>BIO_read()</b>. Thus, unless the caller calls <b>BIO_dgram_set_peer()</b> immediately prior to every call to <b>BIO_write()</b>, or never calls <b>BIO_read()</b>, any host on the network may cause future datagrams written to be redirected to that host. Therefore, it is recommended that users either use <b>BIO_s_dgram()</b> only with a connected socket, or, if using <b>BIO_s_dgram()</b> with an unconnected socket, to use the <b>BIO_sendmmsg</b>(3) and <b>BIO_recvmmsg</b>(3) methods only and forego use of <b>BIO_read</b>(3) and <b>BIO_write</b>(3). An exception is where <b>DTLSv1_listen</b>(3) must be used; see <b>DTLSv1_listen</b>(3) for further discussion.</li> <li>Unlike <b>BIO_read</b>(3) and <b>BIO_write</b>(3), the <b>BIO_sendmmsg</b>(3) and <b>BIO_recvmmsg</b>(3) methods are stateless and do not cause the internal state of the <b>BIO_s_datagram()</b> to change.</li>
</ul>
<p>Various controls are available for configuring the <b>BIO_s_datagram()</b> using <b>BIO_ctrl</b>(3):</p>
<dl> 
<dt>BIO_ctrl_dgram_connect (BIO_CTRL_DGRAM_CONNECT)</dt> 
<dd>This is equivalent to calling <b>BIO_dgram_set_peer</b>(3). <p>Despite its name, this function does not cause the underlying socket to become connected.</p> </dd> 
<dt>BIO_ctrl_set_connected (BIO_CTRL_SET_CONNECTED)</dt> 
<dd>This informs the <b>BIO_s_datagram()</b> whether the underlying socket has been connected, and therefore how the <b>BIO_s_datagram()</b> should attempt to use the socket. <p>If the <i>peer</i> argument is non-NULL, <b>BIO_s_datagram()</b> assumes that the underlying socket has been connected and will attempt to use the socket using OS APIs which do not specify peer addresses (for example, <b><a href="/docs/linux/man/3-send/">send</a></b>(3) and <b><a href="/docs/linux/man/3-recv/">recv</a></b>(3) or similar). The <i>peer</i> argument should specify the peer address to which the socket is connected.</p> <p>If the <i>peer</i> argument is NULL, <b>BIO_s_datagram()</b> assumes that the underlying socket is not connected and will attempt to use the socket using an OS APIs which specify peer addresses (for example, <b><a href="/docs/linux/man/3-sendto/">sendto</a></b>(3) and <b><a href="/docs/linux/man/3-recvfrom/">recvfrom</a></b>(3)).</p> <p>This control does not affect the operation of <b>BIO_sendmmsg</b>(3) or <b>BIO_recvmmsg</b>(3).</p> </dd> 
<dt>BIO_dgram_get_peer (BIO_CTRL_DGRAM_GET_PEER)</dt> 
<dd>This outputs a <b>BIO_ADDR</b> which specifies one of the following values, whichever happened most recently:</dd>
</dl> <ul> <li>The peer address last passed to <b>BIO_dgram_set_peer()</b>, <b>BIO_ctrl_dgram_connect()</b> or <b>BIO_ctrl_set_connected()</b>.</li> <li>The peer address of the datagram last received by a call to <b>BIO_read()</b>.</li>
</ul> 
<dl> 
<dt>BIO_dgram_set_peer (BIO_CTRL_DGRAM_SET_PEER)</dt> 
<dd>Sets the peer address to be used for subsequent writes to this BIO. <p>Warning: When used with an unconnected network socket, the value set may be modified by future calls to <b>BIO_read</b>(3), making use of <b>BIO_s_datagram()</b> hazardous when used with unconnected network sockets; see above.</p> <p>This does not affect the operation of <b>BIO_sendmmsg</b>(3). <b>BIO_recvmmsg</b>(3) does not affect the value set by <b>BIO_dgram_set_peer()</b>.</p> </dd> 
<dt>BIO_dgram_detect_peer_addr (BIO_CTRL_DGRAM_DETECT_PEER_ADDR)</dt> 
<dd>This is similar to <b>BIO_dgram_get_peer()</b> except that if the peer address has not been set on the BIO object, an OS call such as <b><a href="/docs/linux/man/2-getpeername/">getpeername</a></b>(2) will be attempted to try and autodetect the peer address to which the underlying socket is connected. Other BIOs may also implement this control if they are capable of sensing a peer address, without necessarily also implementing <b>BIO_dgram_set_peer()</b> and <b>BIO_dgram_get_peer()</b>.</dd> 
<dt>BIO_dgram_recv_timeout (BIO_CTRL_DGRAM_GET_RECV_TIMER_EXP)</dt> 
<dd>Returns 1 if the last I/O operation performed on the BIO (for example, via a call to <b>BIO_read</b>(3)) may have been caused by a receive timeout.</dd> 
<dt>BIO_dgram_send_timedout (BIO_CTRL_DGRAM_GET_SEND_TIMER_EXP)</dt> 
<dd>Returns 1 if the last I/O operation performed on the BIO (for example, via a call to <b>BIO_write</b>(3)) may have been caused by a send timeout.</dd> 
<dt>BIO_dgram_get_mtu_overhead (BIO_CTRL_DGRAM_GET_MTU_OVERHEAD)</dt> 
<dd>Returns a quantity in bytes which is a rough estimate of the number of bytes of overhead which should typically be added to a datagram payload size in order to estimate the final size of the Layer 3 (e.g. IP) packet which will contain the datagram. In most cases, the maximum datagram payload size which can be transmitted can be determined by determining the link MTU in bytes and subtracting the value returned by this call. <p>The value returned by this call depends on the network layer protocol being used.</p> <p>The value returned is not fully reliable because datagram overheads can be higher in atypical network configurations, for example where IPv6 extension headers or IPv4 options are used.</p> </dd> 
<dt>BIO_CTRL_DGRAM_SET_DONT_FRAG</dt> 
<dd>If <i>num</i> is nonzero, configures the underlying network socket to enable Don't Fragment mode, in which datagrams will be set with the IP Don't Fragment (DF) bit set. If <i>num</i> is zero, Don't Fragment mode is disabled.</dd> 
<dt>BIO_CTRL_DGRAM_QUERY_MTU</dt> 
<dd>Queries the OS for its assessment of the Path MTU for the destination to which the underlying network socket, and returns that Path MTU in bytes. This control can only be used with a connected socket. <p>This is not supported on all platforms and depends on OS support being available. Returns 0 on failure.</p> </dd> 
<dt>BIO_CTRL_DGRAM_MTU_DISCOVER</dt> 
<dd>This control requests that Path MTU discovery be enabled on the underlying network socket.</dd> 
<dt>BIO_CTRL_DGRAM_GET_FALLBACK_MTU</dt> 
<dd>Returns the estimated minimum size of datagram payload which should always be supported on the BIO. This size is determined by the minimum MTU required to be supported by the applicable underlying network layer. Use of datagrams of this size may lead to suboptimal performance, but should be routable in all circumstances. The value returned is the datagram payload size in bytes and does not include the size of layer 3 or layer 4 protocol headers.</dd> 
<dt>BIO_CTRL_DGRAM_MTU_EXCEEDED</dt> 
<dd>Returns 1 if the last attempted write to the BIO failed due to the size of the attempted write exceeding the applicable MTU.</dd> 
<dt>BIO_CTRL_DGRAM_SET_NEXT_TIMEOUT</dt> 
<dd>Accepts a pointer to a <b>struct timeval</b>. If the time specified is zero, disables receive timeouts. Otherwise, configures the specified time interval as the receive timeout for the socket for the purposes of future <b>BIO_read</b>(3) calls.</dd> 
<dt>BIO_CTRL_DGRAM_SET_PEEK_MODE</dt> 
<dd>If <b>num</b> is nonzero, enables peek mode; otherwise, disables peek mode. Where peek mode is enabled, calls to <b>BIO_read</b>(3) read datagrams from the underlying network socket in peek mode, meaning that a future call to <b>BIO_read</b>(3) will yield the same datagram until peek mode is disabled. <p><b>BIO_recvmmsg</b>(3) is not affected by this control.</p> </dd>
</dl>
<p><b>BIO_new_dgram()</b> is a helper function which instantiates a <b>BIO_s_datagram()</b> and sets the BIO to use the socket given in <i>fd</i> by calling <b>BIO_set_fd()</b>.</p> <h2>RETURN VALUES</h2>
<p><b>BIO_s_datagram()</b> returns a BIO method.</p>
<p><b>BIO_new_dgram()</b> returns a BIO on success and NULL on failure.</p>
<p><b>BIO_ctrl_dgram_connect()</b>, <b>BIO_ctrl_set_connected()</b> and <b>BIO_dgram_set_peer()</b> return 1 on success and 0 on failure.</p>
<p><b>BIO_dgram_get_peer()</b> and <b>BIO_dgram_detect_peer_addr()</b> return 0 on failure and the number of bytes for the outputted address representation (a positive value) on success.</p>
<p><b>BIO_dgram_recv_timedout()</b> and <b>BIO_dgram_send_timedout()</b> return 0 or 1 depending on the circumstance; see discussion above.</p>
<p><b>BIO_dgram_get_mtu_overhead()</b> returns a value in bytes.</p> <h2>SEE ALSO</h2>
<p><b>BIO_sendmmsg</b>(3), <b>BIO_s_dgram_pair</b>(3), <b>DTLSv1_listen</b>(3), <b>bio</b>(7)</p> <h2>HISTORY</h2>
<p><b>BIO_dgram_detect_peer_addr()</b> was added in OpenSSL 3.2.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2022-2026 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
