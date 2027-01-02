---
title: "nng_dialer(5)"
name: "nng_dialer"
section: "5"
letter: "n"
url: "/docs/linux/man/5-nng_dialer/"
description: "nng_dialer – dialer"
---

<p>nng_dialer – dialer</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
typedef struct nng_dialer_s nng_dialer;</code></pre><h2>DESCRIPTION</h2>
<p>An nng_dialer is a handle to a dialer object, which is responsible for creating a single nng_pipe at a time by establishing an outgoing connection.</p>
<p>If the connection is broken, or fails, the dialer object will automatically attempt to reconnect, and will keep doing so until the dialer or socket is destroyed.</p>
<p>Dialer objects are created by the nng_dialer_create() or nng_dial() functions, and are always associated with a single nng_socket.</p>

<p><br/>
<b>Important</b></p><p>The nng_dialer structure is always passed by value (both <br/> for input parameters and return values), and should be treated opaquely. Passing structures this way gives the compiler a chance to perform accurate type checks in functions passing values of this type.</p>
 
<p><br/>
<b>Tip</b></p><p>A given nng_socket may have multiple dialer <br/> objects, multiple listener objects, or even some of both.</p>
 
<p><br/>
<b>Tip</b></p><p>The client/server relationship described by dialer/listener is <br/> completely orthogonal to any similar relationship in the protocols. For example, a <i>rep</i> socket may use a dialer to connect to a listener on an <i>req</i> socket. This orthogonality can lead to innovative solutions to otherwise challenging communications problems.</p>
 <p>Dialer objects may be destroyed by the nng_dialer_close() function. They are also closed when their associated socket is closed.</p> <h3>Initialization</h3>
<p>A dialer may be initialized using the macro NNG_DIALER_INITIALIZER before it is opened, to prevent confusion with valid open dialers.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-nng_dial/">nng_dial</a>(3), <a href="/docs/linux/man/3-nng_dialer_close/">nng_dialer_close</a>(3), <a href="/docs/linux/man/3-nng_dialer_create/">nng_dialer_create</a>(3), <a href="/docs/linux/man/3-nng_dialer_getopt/">nng_dialer_getopt</a>(3), <a href="/docs/linux/man/3-nng_dialer_id/">nng_dialer_id</a>(3), <a href="/docs/linux/man/3-nng_dialer_setopt/">nng_dialer_setopt</a>(3), <a href="/docs/linux/man/3-nng_dialer_start/">nng_dialer_start</a>(3), nng_listener(5), nng_pipe(5), nng_socket(5), nng(7)</p>
