---
title: "nng_tcp(7)"
name: "nng_tcp"
section: "7"
letter: "n"
url: "/docs/linux/man/7-nng_tcp/"
description: "nng_tcp – TCP/IP transport"
---

<p>nng_tcp – TCP/IP transport</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/transport/tcp/tcp.h&gt;
int nng_tcp_register(void);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>tcp</i> transport provides communication support between sockets across a TCP/IP network. Both IPv4 and IPv6 are supported when the underlying platform also supports it.</p> <h3>Registration</h3>
<p>This transport is generally built-in to the core of <i>NNG</i>, so no extra steps to use it should be necessary.</p> <h3>URI Format</h3>
<p>This transport uses URIs using the scheme tcp://, followed by an IP address or hostname, followed by a colon and finally a TCP port number. For example, to contact port 80 on the localhost either of the following URIs could be used: tcp://127.0.0.1:80 or tcp://localhost:80.</p>
<p>A URI may be restricted to IPv6 using the scheme tcp6://, and may be restricted to IPv4 using the scheme tcp4://.</p>

<p><br/>
<b>Note</b></p><p>Specifying tcp6:// may not prevent IPv4 hosts from being used with <br/> IPv4-in-IPv6 addresses, particularly when using a wildcard hostname with listeners. The details of this varies across operating systems.</p>
 
<p><br/>
<b>Note</b></p><p>Both tcp6:// and tcp4:// are specific to <i>NNG</i>, and might not <br/> be understood by other implementations.</p>
 
<p><br/>
<b>Tip</b></p><p>We recommend using either numeric IP addresses, or names that are <br/> specific to either IPv4 or IPv6 to prevent confusion and surprises.</p>
 <p>When specifying IPv6 addresses, the address must be enclosed in square brackets ([]) to avoid confusion with the final colon separating the port.</p>
<p>For example, the same port 80 on the IPv6 loopback address (::1) would be specified as tcp://[::1]:80.</p>
<p>The special value of 0 (INADDR_ANY) can be used for a listener to indicate that it should listen on all interfaces on the host. A short-hand for this form is to either omit the address, or specify the asterisk (*) character. For example, the following three URIs are all equivalent, and could be used to listen to port 9999 on the host:</p>

<p>1.tcp://0.0.0.0:9999</p>

<p>2.tcp://*:9999</p>

<p>3.tcp://:9999</p>
<p>The entire URI must be less than NNG_MAXADDRLEN bytes long.</p> <h3>Socket Address</h3>
<p>When using an nng_sockaddr structure, the actual structure is either of type nng_sockaddr_in (for IPv4) or nng_sockaddr_in6 (for IPv6).</p> <h3>Transport Options</h3>
<p>The following transport options are supported by this transport, where supported by the underlying platform.</p>

<p>•NNG_OPT_LOCADDR</p>

<p>•NNG_OPT_REMADDR</p>

<p>•NNG_OPT_TCP_KEEPALIVE</p>

<p>•NNG_OPT_TCP_NODELAY</p>

<p>•NNG_OPT_URL</p> <h2>SEE ALSO</h2>
<p>nng_options(5), nng_sockaddr(5), nng_sockaddr_in(5), nng_sockaddr_in6(5), nng_tcp_options(5), nng(7)</p>
