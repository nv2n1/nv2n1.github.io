---
title: "NET_ReceiveDatagram(3)"
name: "net_receivedatagram"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net_receivedatagram/"
description: "NET_ReceiveDatagram – Receive a new packet that a remote system sent to a datagram socket."
---

<p>NET_ReceiveDatagram – Receive a new packet that a remote system sent to a datagram socket.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_net/SDL_net.h&gt;
bool NET_ReceiveDatagram(NET_DatagramSocket *sock, NET_Datagram **dgram);</code></pre><h2>DESCRIPTION</h2>
<p>Datagram sockets send packets of data. They either arrive as complete packets or they don't arrive at all, so you'll never receive half a packet.</p>
<p>This call never blocks; if no new data is available at the time of the call, it returns true immediately. The caller can try again later.</p>
<p>On a successful call to this function, it returns true, even if no new packets are available, so you should check for a successful return and a non-NULL value in <b>*dgram</b> to decide if a new packet is available.</p>
<p>You must pass received packets to <b>NET_DestroyDatagram</b> when you are done with them. If you want to save the sender's address past this time, it is safe to call <b>NET_RefAddress</b>() on the address and hold onto the pointer, so long as you call <b>NET_UnrefAddress</b>() on it when you are done with it.</p>
<p>Since datagrams can arrive from any address or port on the network without prior warning, this information is available in the <b>NET_Datagram</b> object that is provided by this function, and this is the only way to know who to reply to. Even if you aren't acting as a &quot;server,&quot; packets can still arrive at your socket if someone sends one.</p>
<p>If there's a fatal error, this function will return false. Datagram sockets generally won't report failures, because there is no state like a &quot;connection&quot; to fail at this level, but may report failure for unrecoverable system-level conditions; once a datagram socket fails, you should assume it is no longer usable and should destroy it with SDL_DestroyDatagramSocket().</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>sock</i></dt> 
<dd>the datagram socket to send data through.</dd> 
<dt><i>dgram</i></dt> 
<dd>a pointer to the datagram packet pointer.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns true if data sent or queued for transmission, false on failure; call SDL_GetError() for details.</p>
 <h2>THREAD SAFETY</h2>
<p>You should not operate on the same socket from multiple threads at the same time without supplying a serialization mechanism. However, different threads may access different sockets at the same time without problems.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_net 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>NET_SendDatagram</b>(3), <b>NET_DestroyDatagram</b>(3)</p>
