---
title: "NET_DestroyDatagram(3)"
name: "net_destroydatagram"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net_destroydatagram/"
description: "NET_DestroyDatagram – Dispose of a datagram packet previously received."
---

<p>NET_DestroyDatagram – Dispose of a datagram packet previously received.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_net/SDL_net.h&gt;
void NET_DestroyDatagram(NET_Datagram *dgram);</code></pre><h2>DESCRIPTION</h2>
<p>You must pass packets received through <b>NET_ReceiveDatagram</b> to this function when you are done with them. This will free resources used by this packet and unref its <b>NET_Address</b>.</p>
<p>If you want to save the sender's address from the packet past this time, it is safe to call <b>NET_RefAddress</b>() on the address and hold onto its pointer, so long as you call <b>NET_UnrefAddress</b>() on it when you are done with it.</p>
<p>Once you call this function, the datagram pointer becomes invalid and should not be used again by the app.</p>
 <h2>FUNCTION PARAMETERS</h2>
<dl> 
<dt><i>dgram</i></dt> 
<dd>the datagram packet to destroy.</dd>
</dl> <h2>THREAD SAFETY</h2>
<p>It is safe to call this function from any thread.</p>
 <h2>AVAILABILITY</h2>
<p>This function is available since SDL_net 3.0.0.</p>
