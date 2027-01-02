---
title: "NET_Server(3)"
name: "net_server"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net_server/"
description: "NET_Server – The receiving end of a stream connection."
---

<p>NET_Server – The receiving end of a stream connection.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_net/SDL_net.h&gt;
typedef struct NET_Server NET_Server;</code></pre><h2>DESCRIPTION</h2>
<p>This is an opaque datatype, to be treated by the app as a handle.</p>
<p>Internally, this is what BSD sockets refers to as a &quot;listen socket&quot;. Clients attempt to connect to a server, and if the server accepts the connection, will provide the app with a stream socket to send and receive data over that connection.</p>
 <h2>AVAILABILITY</h2>
<p>This datatype is available since SDL_net 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>NET_CreateServer</b>(3)</p>
