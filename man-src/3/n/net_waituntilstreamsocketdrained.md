---
title: "NET_WaitUntilStreamSocketDrained(3)"
name: "net_waituntilstreamsocketdrained"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net_waituntilstreamsocketdrained/"
description: "NET_WaitUntilStreamSocketDrained – Block until all of a stream socket's pending data is sent."
---

<p>NET_WaitUntilStreamSocketDrained – Block until all of a stream socket's pending data is sent.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_net/SDL_net.h&gt;
int NET_WaitUntilStreamSocketDrained(NET_StreamSocket *sock, Sint32 timeout);</code></pre><h2>DESCRIPTION</h2>
<p>If <b>NET_WriteToStreamSocket</b>() couldn't send all its data immediately, it will queue it to be sent later. This function lets the app sleep until all the data is transmitted.</p>
<p>This function takes a timeout value, represented in milliseconds, of how long to wait for transmission to complete. Specifying a timeout of -1 instructs the library to wait indefinitely, and a timeout of 0 just checks the current status and returns immediately (and is functionally equivalent to calling <b>NET_GetStreamSocketPendingWrites</b>).</p>
<p>If you don't want your program to block, you can call <b>NET_GetStreamSocketPendingWrites</b> from time to time until you get a result &lt;= 0.</p>
<p>If the connection has failed (remote side dropped us, or one of a million other networking failures occurred), this function will report failure by returning -1. Stream sockets only report failure for unrecoverable conditions; once a stream socket fails, you should assume it is no longer usable and should destroy it with <b>NET_DestroyStreamSocket</b>().</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>sock</i></dt> 
<dd>the stream socket to wait on.</dd> 
<dt><i>timeout</i></dt> 
<dd>Number of milliseconds to wait for draining to complete. -1 to wait indefinitely, 0 to check once without waiting.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns number of bytes still pending transmission, -1 on failure; call SDL_GetError() for details.</p>
 <h2>THREAD SAFETY</h2>
<p>You should not operate on the same socket from multiple threads at the same time without supplying a serialization mechanism. However, different threads may access different sockets at the same time without problems.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_net 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>NET_WriteToStreamSocket</b>(3), <b>NET_GetStreamSocketPendingWrites</b>(3)</p>
