---
title: "nng_listener(5)"
name: "nng_listener"
section: "5"
letter: "n"
url: "/docs/linux/man/5-nng_listener/"
description: "nng_listener – listener"
---

<p>nng_listener – listener</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
typedef struct nng_listener_s nng_listener;</code></pre><h2>DESCRIPTION</h2>
<p>An nng_listener is a handle to a listener object, which is responsible for creating nng_pipe objects by accepting incoming connections. A given listener object may create many pipes at the same time, much like an HTTP server can have many connections to multiple clients simultaneously.</p>
<p>Listener objects are created by the nng_listener_create() or nng_listen() functions, and are always associated with a single nng_socket.</p>

<p><br/>
<b>Important</b></p><p>The nng_listener structure is always passed by value (both <br/> for input parameters and return values), and should be treated opaquely. Passing structures this way gives the compiler a chance to perform accurate type checks in functions passing values of this type.</p>
 
<p><br/>
<b>Tip</b></p><p>A given nng_socket may have multiple listener <br/> objects, multiple dialer objects, or even some of both.</p>
 
<p><br/>
<b>Tip</b></p><p>The client/server relationship described by dialer/listener is <br/> completely orthogonal to any similar relationship in the protocols. For example, a <i>rep</i> socket may use a dialer to connect to a listener on an <i>req</i> socket. This orthogonality can lead to innovative solutions to otherwise challenging communications problems.</p>
 <p>Listener objects may be destroyed by the nng_listener_close() function. They are also closed when their associated socket is closed.</p> <h3>Initialization</h3>
<p>A listener may be initialized using the macro NNG_LISTENER_INITIALIZER before it is opened, to prevent confusion with valid open listener.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-nng_listen/">nng_listen</a>(3), <a href="/docs/linux/man/3-nng_listener_close/">nng_listener_close</a>(3), <a href="/docs/linux/man/3-nng_listener_create/">nng_listener_create</a>(3), <a href="/docs/linux/man/3-nng_listener_getopt/">nng_listener_getopt</a>(3), <a href="/docs/linux/man/3-nng_listener_id/">nng_listener_id</a>(3), <a href="/docs/linux/man/3-nng_listener_setopt/">nng_listener_setopt</a>(3), <a href="/docs/linux/man/3-nng_listener_start/">nng_listener_start</a>(3), nng_dialer(5), nng_pipe(5), nng_socket(5), nng(7)</p>
