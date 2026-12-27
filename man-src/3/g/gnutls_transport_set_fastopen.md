---
title: "gnutls_transport_set_fastopen(3)"
name: "gnutls_transport_set_fastopen"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_transport_set_fastopen/"
description: "gnutls_transport_set_fastopen – API function"
---

<p>gnutls_transport_set_fastopen – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/socket.h&gt;
void gnutls_transport_set_fastopen(gnutls_session_t session, int fd, struct sockaddr * connect_addr, socklen_t connect_addrlen, unsigned int flags);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_session_t session</dt> 
<dd>is a <b>gnutls_session_t</b> type.</dd> 
<dt>int fd</dt> 
<dd>is the session's socket descriptor</dd> 
<dt>struct sockaddr * connect_addr</dt> 
<dd>is the address we want to connect to</dd> 
<dt>socklen_t connect_addrlen</dt> 
<dd>is the length of <i>connect_addr</i></dd> 
<dt>unsigned int flags</dt> 
<dd>must be zero</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Enables TCP Fast Open (TFO) for the specified TLS client session. That means that TCP connection establishment and the transmission of the first TLS client hello packet are combined. The peer's address must be specified in <i>connect_addr</i> and <i>connect_addrlen</i> , and the socket specified by <i>fd</i> should not be connected.</p>
<p>TFO only works for TCP sockets of type AF_INET and AF_INET6. If the OS doesn't support TCP fast open this function will result to gnutls using <b>connect()</b> transparently during the first write.</p> <h2>NOTE</h2>
<p>This function overrides all the transport callback functions. If this is undesirable, TCP Fast Open must be implemented on the user callback functions without calling this function. When using this function, transport callbacks must not be set, and <b>gnutls_transport_set_ptr()</b> or <b>gnutls_transport_set_int()</b> must not be called.</p>
<p>On GNU/Linux TFO has to be enabled at the system layer, that is in /proc/sys/net/ipv4/tcp_fastopen, bit 0 has to be set.</p>
<p>This function has no effect on server sessions.</p> <h2>SINCE</h2>
<p>3.5.3</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
