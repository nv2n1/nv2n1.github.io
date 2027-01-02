---
title: "nng_tcp_options(5)"
name: "nng_tcp_options"
section: "5"
letter: "n"
url: "/docs/linux/man/5-nng_tcp_options/"
description: "nng_tcp_options – TCP-specific options"
---

<p>nng_tcp_options – TCP-specific options</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
#define NNG_OPT_TCP_NODELAY    "tcp-nodelay"
#define NNG_OPT_TCP_KEEPALIVE  "tcp-keepalive"
#define NNG_OPT_TCP_BOUND_PORT "tcp-bound-port"</code></pre><h2>DESCRIPTION</h2>
<p>This page documents the various standard options that can be set or retrieved on objects using TCP.</p>
<p>The option names should always be used by their symbolic definitions.</p>
<p>In the following list of options, the name of the option is supplied, along with the data type of the underlying value.</p>
<p>Some options are only meaningful or supported in certain contexts, or may have other access restrictions. An attempt has been made to include details about such restrictions in the description of the option.</p>
<p>The following options are generally application to objects making use of TCP/IP communications.</p> <h3>TCP Options</h3>
<p>NNG_OPT_TCP_NODELAY</p>
<p>(bool) This option is used to disable (or enable) the use of Nagle’s algorithm for TCP connections.</p>
<p><br/>
<b>Note</b></p><p>This setting may apply to transports that are built on top of TCP. <br/> See the transport documentation for each transport for details.</p>
 <p>When true (the default), messages are sent immediately by the underlying TCP stream without waiting to gather more data.</p>
<p>When false, Nagle’s algorithm is enabled, and the TCP stream may wait briefly in attempt to coalesce messages. Nagle’s algorithm is useful on low-bandwidth connections to reduce overhead, but it comes at a cost to latency.</p>
<p>When used on a dialer or a listener, the value affects how newly created connections will be configured.</p> <p>NNG_OPT_TCP_KEEPALIVE</p>
<p>(bool) This option is used to enable the sending of keep-alive messages on the underlying TCP stream. This option is false by default.</p>
<p><br/>
<b>Note</b></p><p>This setting may apply to transports that are built on top of TCP. <br/> See the transport documentation for each transport for details.</p>
 <p>When enabled, if no messages are seen for a period of time, then a zero length TCP message is sent with the ACK flag set in an attempt to tickle some traffic from the peer. If none is still seen (after some platform-specific number of retries and timeouts), then the remote peer is presumed dead, and the connection is closed.</p>
<p>When used on a dialer or a listener, the value affects how newly created connections will be configured.</p>

<p><br/>
<b>Tip</b></p><p>This option has two purposes. <br/> First, it can be used to detect dead peers on an otherwise quiescent network. Second, it can be used to keep connection table entries in NAT and other middleware from being expiring due to lack of activity.</p>
 <p>NNG_OPT_TCP_BOUND_PORT</p>
<p>(int) This option is available on listeners, after the listern has bound to a port, and provides the port bound to in native byte order. This is most useful when using a listener with an ephemeral port (configured by using port 0 at configuration time), as it allows the caller to determine the actual ephemeral port that was chosen by the system. While the value is of type int, it will be a legal TCP port number, that is a value between 1 and 65535, inclusive.</p> <h3>Inherited Options</h3>
<p>Generally, the following option values are also available for TCP objects, when appropriate for the context:</p>

<p>•NNG_OPT_LOCADDR</p>

<p>•NNG_OPT_REMADDR</p> <h2>SEE ALSO</h2>
<p>nng_tcp_dialer_getopt(3tcp), nng_tcp_dialer_setopt(3tcp), nng_tcp_getopt(3tcp), nng_tcp_listener_getopt(3tcp), nng_tcp_listener_setopt(3tcp), nng_tcp_setopt(3tcp), nng_options(5) nng(7)</p>
