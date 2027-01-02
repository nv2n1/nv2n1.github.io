---
title: "NET_DestroyServer(3)"
name: "net_destroyserver"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net_destroyserver/"
description: "NET_DestroyServer – Dispose of a previously-created server."
---

<p>NET_DestroyServer – Dispose of a previously-created server.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_net/SDL_net.h&gt;
void NET_DestroyServer(NET_Server *server);</code></pre><h2>DESCRIPTION</h2>
<p>This will immediately disconnect any pending client connections that had not yet been accepted, but will not disconnect any existing accepted connections (which can still be used and must be destroyed separately). Further attempts to make new connections to this server will fail on the client side.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>server</i></dt> 
<dd>server to destroy.</dd>
</dl> <h2>THREAD SAFETY</h2>
<p>You should not operate on the same server from multiple threads at the same time without supplying a serialization mechanism. However, different threads may access different servers at the same time without problems.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_net 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>NET_CreateServer</b>(3)</p>
