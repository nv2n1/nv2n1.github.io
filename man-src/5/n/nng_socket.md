---
title: "nng_socket(5)"
name: "nng_socket"
section: "5"
letter: "n"
url: "/docs/linux/man/5-nng_socket/"
description: "nng_socket – socket handle"
---

<p>nng_socket – socket handle</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
typedef struct nng_socket_s nng_socket;</code></pre><h2>DESCRIPTION</h2>
<p>An nng_socket is a handle to an underlying socket object. All communication between the application and remote Scalability Protocol peers is done through sockets. A given socket can have multiple dialers (nng_dialer) and/or listeners (nng_listener), and multiple pipes (nng_pipe), and may be connected to multiple transports at the same time. However, a given socket will have exactly one protocol associated with it, and is responsible for any state machines or other protocol-specific logic.</p>

<p><br/>
<b>Important</b></p><p>The nng_socket structure is always passed by value (both <br/> for input parameters and return values), and should be treated opaquely. Passing structures this way gives the compiler a chance to perform accurate type checks in functions passing values of this type.</p>
 <p>Each nng_socket is created by a protocol-specific constructor, such as nng_rep_open(). When the socket is no longer needed, it can be closed with nng_close().</p> <h3>Initialization</h3>
<p>A socket may be initialized using the macro NNG_SOCKET_INITIALIZER before it is opened, to prevent confusion with valid open sockets.</p>
<p>For example:</p>
 <pre>nng_socket s = NNG_SOCKET_INITIALIZER;</pre> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-libnng/">libnng</a>(3), <a href="/docs/linux/man/3-nng_close/">nng_close</a>(3), <a href="/docs/linux/man/3-nng_getopt/">nng_getopt</a>(3), <a href="/docs/linux/man/3-nng_setopt/">nng_setopt</a>(3), <a href="/docs/linux/man/3-nng_socket_id/">nng_socket_id</a>(3), nng_dialer(5), nng_listener(5), nng_options(5), nng(7)</p>
