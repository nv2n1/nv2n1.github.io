---
title: "NET_GetConnectionStatus(3)"
name: "net_getconnectionstatus"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net_getconnectionstatus/"
description: "NET_GetConnectionStatus – Check if a stream socket is connected, without blocking."
---

<p>NET_GetConnectionStatus – Check if a stream socket is connected, without blocking.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_net/SDL_net.h&gt;
NET_Status NET_GetConnectionStatus(NET_StreamSocket *sock);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>NET_StreamSocket</b> objects returned by <b>NET_CreateClient</b> take time to do negotiate a connection to a server, so it does so _asynchronously_ instead of making your program wait an indefinite amount of time.</p>
<p>This function allows you to check the progress of that work without blocking.</p>
<p>Connection can fail after some time (server took a while to respond, and then rejected the connection), so be sure to check the result of this function instead of assuming it worked because it's non-zero!</p>
<p>Once a connection is successfully made, the stream socket can be used to send and receive data with the server.</p>
<p>Note that if the connection succeeds, but later the connection is dropped, this will still report the connection as successful, as it only deals with the initial asynchronous work of getting connected; you'll know the connection dropped later when your reads and writes report failures.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>sock</i></dt> 
<dd>the stream socket to query.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns <b>NET_SUCCESS</b> if successfully connected, <b>NET_FAILURE</b> if connection failed, <b>NET_WAITING</b> if still connecting; if <b>NET_FAILURE</b>, call SDL_GetError() for details.</p>
 <h2>THREAD SAFETY</h2>
<p>You should not operate on the same socket from multiple threads at the same time without supplying a serialization mechanism. However, different threads may access different sockets at the same time without problems.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_net 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>NET_WaitUntilConnected</b>(3)</p>
