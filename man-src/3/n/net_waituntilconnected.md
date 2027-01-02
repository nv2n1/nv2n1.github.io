---
title: "NET_WaitUntilConnected(3)"
name: "net_waituntilconnected"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net_waituntilconnected/"
description: "NET_WaitUntilConnected – Block until a stream socket has connected to a server."
---

<p>NET_WaitUntilConnected – Block until a stream socket has connected to a server.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_net/SDL_net.h&gt;
NET_Status NET_WaitUntilConnected(NET_StreamSocket *sock, Sint32 timeout);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>NET_StreamSocket</b> objects returned by <b>NET_CreateClient</b> take time to do their work, so it does so _asynchronously_ instead of making your program wait an indefinite amount of time.</p>
<p>However, if you want your program to sleep until the connection is complete, you can call this function.</p>
<p>This function takes a timeout value, represented in milliseconds, of how long to wait for resolution to complete. Specifying a timeout of -1 instructs the library to wait indefinitely, and a timeout of 0 just checks the current status and returns immediately (and is functionally equivalent to calling <b>NET_GetConnectionStatus</b>).</p>
<p>Connections can fail after some time (server took awhile to respond at all, and then refused the connection outright), so be sure to check the result of this function instead of assuming it worked!</p>
<p>Once a connection is successfully made, the socket may read data from, or write data to, the connected server.</p>
<p>If you don't want your program to block, you can call <b>NET_GetConnectionStatus</b>() from time to time until you get a non-zero result.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>sock</i></dt> 
<dd>The <b>NET_StreamSocket</b> object to wait on.</dd> 
<dt><i>timeout</i></dt> 
<dd>Number of milliseconds to wait for resolution to complete. -1 to wait indefinitely, 0 to check once without waiting.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns <b>NET_SUCCESS</b> if successfully connected, <b>NET_FAILURE</b> if connection failed, <b>NET_WAITING</b> if still connecting (this function timed out without resolution); if <b>NET_FAILURE</b>, call SDL_GetError() for details.</p>
 <h2>THREAD SAFETY</h2>
<p>You should not operate on the same socket from multiple threads at the same time without supplying a serialization mechanism. However, different threads may access different socket at the same time without problems.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_net 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>NET_GetConnectionStatus</b>(3)</p>
