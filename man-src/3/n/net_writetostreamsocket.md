---
title: "NET_WriteToStreamSocket(3)"
name: "net_writetostreamsocket"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net_writetostreamsocket/"
description: "NET_WriteToStreamSocket – Send bytes over a stream socket to a remote system."
---

<p>NET_WriteToStreamSocket – Send bytes over a stream socket to a remote system.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_net/SDL_net.h&gt;
bool NET_WriteToStreamSocket(NET_StreamSocket *sock, const void *buf, int buflen);</code></pre><h2>DESCRIPTION</h2>
<p>Stream sockets are _reliable_, which means data sent over them will arrive in the order it was transmitted, and the system will retransmit data as necessary to ensure its delivery. Which is to say, short of catastrophic failure, data will arrive, possibly with severe delays. Also, &quot;catastrophic failure&quot; isn't an uncommon event.</p>
<p>(This is opposed to Datagram sockets, which send chunks of data that might arrive in any order, or not arrive at all, but you never wait for missing chunks to show up.)</p>
<p>Stream sockets are _bidirectional_; you can read and write from the same stream, and the other end of the connection can, too.</p>
<p>This call never blocks; if it can't send the data immediately, the library will queue it for later transmission. You can use <b>NET_GetStreamSocketPendingWrites</b>() to see how much is still queued for later transmission, or <b>NET_WaitUntilStreamSocketDrained</b>() to block until all pending data has been sent.</p>
<p>If the connection has failed (remote side dropped us, or one of a million other networking failures occurred), this function will report failure by returning false. Stream sockets only report failure for unrecoverable conditions; once a stream socket fails, you should assume it is no longer usable and should destroy it with <b>NET_DestroyStreamSocket</b>().</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>sock</i></dt> 
<dd>the stream socket to send data through.</dd> 
<dt><i>buf</i></dt> 
<dd>a pointer to the data to send.</dd> 
<dt><i>buflen</i></dt> 
<dd>the size of the data to send, in bytes.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true if data sent or queued for transmission, false on failure; call SDL_GetError() for details.</p>
 <h2>THREAD SAFETY</h2>
<p>You should not operate on the same socket from multiple threads at the same time without supplying a serialization mechanism. However, different threads may access different sockets at the same time without problems.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_net 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>NET_GetStreamSocketPendingWrites</b>(3), <b>NET_WaitUntilStreamSocketDrained</b>(3), <b>NET_ReadFromStreamSocket</b>(3)</p>
