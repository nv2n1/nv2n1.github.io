---
title: "NET_Datagram(3)"
name: "net_datagram"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net_datagram/"
description: "NET_Datagram – The data provided for new incoming packets from NET_ReceiveDatagram()."
---

<p>NET_Datagram – The data provided for new incoming packets from <b>NET_ReceiveDatagram</b>().</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_net/SDL_net.h&gt;
typedef struct NET_Datagram
{
    NET_Address *addr;  /**&lt; Sender's address. This is unref'd by NET_DestroyDatagram. You only need to ref it if you want to keep it. */
    Uint16 port;  /**&lt; Sender's port. These do not have to come from the same port the receiver is bound to. These are in host byte order, don't byteswap them! */
    Uint8 *buf;  /**&lt; the payload of this datagram. */
    int buflen;  /**&lt; the number of bytes available at `buf`. */
} NET_Datagram;</code></pre><h2>AVAILABILITY</h2>
<p>This datatype is available since SDL_net 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>NET_ReceiveDatagram</b>(3), <b>NET_DestroyDatagram</b>(3)</p>
