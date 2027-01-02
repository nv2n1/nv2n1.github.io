---
title: "NET_DestroyStreamSocket(3)"
name: "net_destroystreamsocket"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net_destroystreamsocket/"
description: "NET_DestroyStreamSocket – Dispose of a previously-created stream socket."
---

<p>NET_DestroyStreamSocket – Dispose of a previously-created stream socket.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_net/SDL_net.h&gt;
void NET_DestroyStreamSocket(NET_StreamSocket *sock);  /* Destroy your sockets when finished with them. Does not block, handles shutdown internally. */</code></pre><h2>DESCRIPTION</h2>
<p>This will immediately disconnect the other side of the connection, if necessary. Further attempts to read or write the socket on the remote end will fail.</p>
<p>This will _abandon_ any data queued for sending that hasn't made it to the socket. If you need this data to arrive, you should wait for it to transmit before destroying the socket with <b>NET_GetStreamSocketPendingWrites</b>() or <b>NET_WaitUntilStreamSocketDrained</b>(). Any data that has arrived from the remote end of the connection that hasn't been read yet is lost.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>sock</i></dt> 
<dd>stream socket to destroy.</dd>
</dl> <h2>THREAD SAFETY</h2>
<p>You should not operate on the same socket from multiple threads at the same time without supplying a serialization mechanism. However, different threads may access different sockets at the same time without problems.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_net 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>NET_CreateClient</b>(3), <b>NET_AcceptClient</b>(3), <b>NET_GetStreamSocketPendingWrites</b>(3), <b>NET_WaitUntilStreamSocketDrained</b>(3)</p>
