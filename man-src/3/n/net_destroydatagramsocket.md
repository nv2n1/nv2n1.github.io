---
title: "NET_DestroyDatagramSocket(3)"
name: "net_destroydatagramsocket"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net_destroydatagramsocket/"
description: "NET_DestroyDatagramSocket – Dispose of a previously-created datagram socket."
---

<p>NET_DestroyDatagramSocket – Dispose of a previously-created datagram socket.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_net/SDL_net.h&gt;
void NET_DestroyDatagramSocket(NET_DatagramSocket *sock);</code></pre><h2>DESCRIPTION</h2>
<p>This will _abandon_ any data queued for sending that hasn't made it to the socket. If you need this data to arrive, you should wait for confirmation from the remote computer in some form that you devise yourself. Queued data is not guaranteed to arrive even if the library made efforts to transmit it here.</p>
<p>Any data that has arrived from the remote end of the connection that hasn't been read yet is lost.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>sock</i></dt> 
<dd>datagram socket to destroy.</dd>
</dl> <h2>THREAD SAFETY</h2>
<p>You should not operate on the same socket from multiple threads at the same time without supplying a serialization mechanism. However, different threads may access different sockets at the same time without problems.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_net 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>NET_CreateDatagramSocket</b>(3), <b>NET_SendDatagram</b>(3), <b>NET_ReceiveDatagram</b>(3)</p>
