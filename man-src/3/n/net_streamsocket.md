---
title: "NET_StreamSocket(3)"
name: "net_streamsocket"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net_streamsocket/"
description: "NET_StreamSocket – An object that represents a streaming connection to another system."
---

<p>NET_StreamSocket – An object that represents a streaming connection to another system.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_net/SDL_net.h&gt;
typedef struct NET_StreamSocket NET_StreamSocket;</code></pre><h2>DESCRIPTION</h2>
<p>This is meant to be a reliable, stream-oriented connection, such as TCP.</p>
<p>Each <b>NET_StreamSocket</b> represents a single connection between systems. Usually, a client app will have one connection to a server app on a different computer, and the server app might have many connections from different clients. Each of these connections communicate over a separate stream socket.</p>
 <h2>AVAILABILITY</h2>
<p>This datatype is available since SDL_net 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>NET_CreateClient</b>(3), <b>NET_WriteToStreamSocket</b>(3), <b>NET_ReadFromStreamSocket</b>(3)</p>
