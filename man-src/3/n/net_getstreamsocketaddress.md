---
title: "NET_GetStreamSocketAddress(3)"
name: "net_getstreamsocketaddress"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net_getstreamsocketaddress/"
description: "NET_GetStreamSocketAddress – Get the remote address of a stream socket."
---

<p>NET_GetStreamSocketAddress – Get the remote address of a stream socket.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_net/SDL_net.h&gt;
NET_Address * NET_GetStreamSocketAddress(NET_StreamSocket *sock);</code></pre><h2>DESCRIPTION</h2>
<p>This reports the address of the remote side of a stream socket, which might still be pending connnection.</p>
<p>This adds a reference to the address; the caller _must_ call <b>NET_UnrefAddress</b>() when done with it.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>sock</i></dt> 
<dd>the stream socket to query.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the socket's remote address, or NULL on error; call SDL_GetError() for details.</p>
 <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_net 3.0.0.</p>
