---
title: "NET_GetStreamSocketPendingWrites(3)"
name: "net_getstreamsocketpendingwrites"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net_getstreamsocketpendingwrites/"
description: "NET_GetStreamSocketPendingWrites – Query bytes still pending transmission on a stream socket."
---

<p>NET_GetStreamSocketPendingWrites – Query bytes still pending transmission on a stream socket.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_net/SDL_net.h&gt;
int NET_GetStreamSocketPendingWrites(NET_StreamSocket *sock);</code></pre><h2>DESCRIPTION</h2>
<p>If <b>NET_WriteToStreamSocket</b>() couldn't send all its data immediately, it will queue it to be sent later. This function lets the app see how much of that queue is still pending to be sent.</p>
<p>The library will try to send more queued data before reporting what's left, but it will not block to do so.</p>
<p>If the connection has failed (remote side dropped us, or one of a million other networking failures occurred), this function will report failure by returning -1. Stream sockets only report failure for unrecoverable conditions; once a stream socket fails, you should assume it is no longer usable and should destroy it with <b>NET_DestroyStreamSocket</b>().</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>sock</i></dt> 
<dd>the stream socket to query.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns number of bytes still pending transmission, -1 on failure; call SDL_GetError() for details.</p>
 <h2>THREAD SAFETY</h2>
<p>You should not operate on the same socket from multiple threads at the same time without supplying a serialization mechanism. However, different threads may access different sockets at the same time without problems.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_net 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>NET_WriteToStreamSocket</b>(3), <b>NET_WaitUntilStreamSocketDrained</b>(3)</p>
