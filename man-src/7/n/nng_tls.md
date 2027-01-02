---
title: "nng_tls(7)"
name: "nng_tls"
section: "7"
letter: "n"
url: "/docs/linux/man/7-nng_tls/"
description: "nng_tls – TLS transport"
---

<p>nng_tls – TLS transport</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/transport/tls/tls.h&gt;
int nng_tls_register(void);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>tls</i> transport provides communication support between peers across a TCP/IP network using <i>TLS v1.2</i> &lt;https://tools.ietf.org/html/rfc5246&gt; on top of <i>TCP</i> &lt;https://tools.ietf.org/html/rfc793&gt;. Both IPv4 and IPv6 are supported when the underlying platform also supports it.</p>
<p>The protocol details are documented in <i>TLS Mapping for Scalability Protocols</i> &lt;http://nanomsg.org/rfcs/sp-tls-v1.html&gt;.</p> <h3>Registration</h3>
<p>Depending upon how the library was built, it may be necessary to register the transport by calling nng_tls_register().</p> <h3>Availability</h3>
<p>The <i>tls</i> transport depends on the use of an external library. As of this writing, <i>mbedTLS</i> &lt;https://tls.mbed.org/&gt; version 2.0 or later is required.</p>

<p><br/>
<b>Tip</b></p><p>Applications may need to add this library (or libraries) to <br/> their link line, particularly when using a statically built library.</p>
 
<p><br/>
<b>Note</b></p><p>The mbedTLS library uses different licensing terms than <br/> <i>NNG</i> itself; as of this writing it is offered under either <i>Apache License 2.0</i> &lt;https://opensource.org/licenses/Apache-2.0&gt; or <i>GNU GPL</i> &lt;https://opensource.org/licenses/gpl-license&gt; terms. You are responsible for understanding and adhering to the license terms of any libraries you use.</p>
 <h3>URI Format</h3>
<p>This transport uses URIs using the scheme tls+tcp://, followed by an IP address or hostname, followed by a colon and finally a TCP port number. For example, to contact port 4433 on the localhost either of the following URIs could be used: tls+tcp://127.0.0.1:4433 or tls+tcp://localhost:4433.</p>
<p>A URI may be restricted to IPv6 using the scheme tls+tcp6://, and may be restricted to IPv4 using the scheme tls+tcp4://.</p>

<p><br/>
<b>Note</b></p><p>Specifying tls+tcp6:// may not prevent IPv4 hosts from being used with <br/> IPv4-in-IPv6 addresses, particularly when using a wildcard hostname with listeners. The details of this varies across operating systems.</p>
 
<p><br/>
<b>Note</b></p><p>Both tls+tcp6:// and tls+tcp4:// are specific to <i>NNG</i>, and may not <br/> be understood by other implementations.</p>
 
<p><br/>
<b>Tip</b></p><p>We recommend using either numeric IP addresses, or names that are <br/> specific to either IPv4 or IPv6 to prevent confusion and surprises.</p>
 <p>When specifying IPv6 addresses, the address must be enclosed in square brackets ([]) to avoid confusion with the final colon separating the port.</p>
<p>For example, the same port 4433 on the IPv6 loopback address ('::1') would be specified as tls+tcp://[::1]:4433.</p>

<p><br/>
<b>Tip</b></p><p>Certificate validation generally works when using names <br/> rather than IP addresses. This transport automatically uses the name supplied in the URL when validating the certificate supplied by the server.</p>
 <p>The special value of 0 (INADDR_ANY) can be used for a listener to indicate that it should listen on all interfaces on the host. A short-hand for this form is to either omit the address, or specify the asterisk (*) character. For example, the following three URIs are all equivalent, and could be used to listen to port 9999 on the host:</p>

<p>1.tls+tcp://0.0.0.0:9999</p>

<p>2.tls+tcp://*:9999</p>

<p>3.tls+tcp://:9999</p>
<p>The entire URI must be less than NNG_MAXADDRLEN bytes long.</p> <h3>Socket Address</h3>
<p>When using an nng_sockaddr structure, the actual structure is either of type nng_sockaddr_in (for IPv4) or nng_sockaddr_in6 (for IPv6).</p> <h3>Transport Options</h3>
<p>The following transport options are available. Note that setting these must be done before the transport is started.</p>

<p>•NNG_OPT_LOCADDR</p>

<p>•NNG_OPT_REMADDR</p>

<p>•NNG_OPT_TCP_KEEPALIVE</p>

<p>•NNG_OPT_TCP_NODELAY</p>

<p>•NNG_OPT_TLS_AUTH_MODE</p>

<p>•NNG_OPT_TLS_CA_FILE</p>

<p>•NNG_OPT_TLS_CERT_KEY_FILE</p>

<p>•NNG_OPT_TLS_CONFIG</p>

<p>•NNG_OPT_TLS_VERIFIED_</p>

<p>•NNG_OPT_TLS_PEER_CN</p>

<p>•NNG_OPT_TLS_PEER_ALT_NAMES</p>

<p>•NNG_OPT_URL</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-nng_tls_config_alloc/">nng_tls_config_alloc</a>(3tls) nng_options(5), nng_sockaddr_in(5), nng_sockaddr_in6(5), nng_tcp_options(5), nng_tls_config(5), nng_tls_options(5), nng(7),</p>
