---
title: "NET_ReadFromStreamSocket(3)"
name: "net_readfromstreamsocket"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net_readfromstreamsocket/"
description: "NET_ReadFromStreamSocket – Receive bytes that a remote system sent to a stream socket."
---

<p>NET_ReadFromStreamSocket – Receive bytes that a remote system sent to a stream socket.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_net/SDL_net.h&gt;
int NET_ReadFromStreamSocket(NET_StreamSocket *sock, void *buf, int buflen);</code></pre><h2>DESCRIPTION</h2>
<p>Stream sockets are _reliable_, which means data sent over them will arrive in the order it was transmitted, and the system will retransmit data as necessary to ensure its delivery. Which is to say, short of catastrophic failure, data will arrive, possibly with severe delays. Also, &quot;catastrophic failure&quot; isn't an uncommon event.</p>
<p>(This is opposed to Datagram sockets, which send chunks of data that might arrive in any order, or not arrive at all, but you never wait for missing chunks to show up.)</p>
<p>Stream sockets are _bidirectional_; you can read and write from the same stream, and the other end of the connection can, too.</p>
<p>This function returns data that has arrived for the stream socket that hasn't been read yet. Data is provided in the order it was sent on the remote side. This function may return less data than requested, depending on what is available at the time, and also the app isn't required to read all available data at once.</p>
<p>This call never blocks; if no new data is available at the time of the call, it returns 0 immediately. The caller can try again later.</p>
<p>If the connection has failed (remote side dropped us, or one of a million other networking failures occurred), this function will report failure by returning -1. Stream sockets only report failure for unrecoverable conditions; once a stream socket fails, you should assume it is no longer usable and should destroy it with <b>NET_DestroyStreamSocket</b>().</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>sock</i></dt> 
<dd>the stream socket to receive data from.</dd> 
<dt><i>buf</i></dt> 
<dd>a pointer to a buffer where received data will be collected.</dd> 
<dt><i>buflen</i></dt> 
<dd>the size of the buffer pointed to by <b>buf</b>, in bytes. This is the maximum that will be read from the stream socket.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns number of bytes read from the stream socket (which can be less than <b>buflen</b> or zero if none available), -1 on failure; call SDL_GetError() for details.</p>
 <h2>THREAD SAFETY</h2>
<p>You should not operate on the same socket from multiple threads at the same time without supplying a serialization mechanism. However, different threads may access different sockets at the same time without problems.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_net 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>NET_WriteToStreamSocket</b>(3)</p>
