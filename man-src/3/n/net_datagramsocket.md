---
title: "NET_DatagramSocket(3)"
name: "net_datagramsocket"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net_datagramsocket/"
description: "NET_DatagramSocket – An object that represents a datagram connection to another system."
---

<p>NET_DatagramSocket – An object that represents a datagram connection to another system.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_net/SDL_net.h&gt;
typedef struct NET_DatagramSocket NET_DatagramSocket;</code></pre><h2>DESCRIPTION</h2>
<p>This is meant to be an unreliable, packet-oriented connection, such as UDP.</p>
<p>Datagram sockets follow different rules than stream sockets. They are not a reliable stream of bytes but rather packets, they are not limited to talking to a single other remote system, they do not maintain a single &quot;connection&quot; that can be dropped, and they are more nimble about network failures at the expense of being more complex to use. What makes sense for your app depends entirely on what your app is trying to accomplish.</p>
<p>Generally the idea of a datagram socket is that you send data one chunk (&quot;packet&quot;) at a time to any address you want, and it arrives whenever it gets there, even if later packets get there first, and maybe it doesn't get there at all, and you don't know when anything of this happens by default.</p>
 <h2>AVAILABILITY</h2>
<p>This datatype is available since SDL_net 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>NET_CreateDatagramSocket</b>(3), <b>NET_SendDatagram</b>(3), <b>NET_ReceiveDatagram</b>(3)</p>
