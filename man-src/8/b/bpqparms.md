---
title: "bpqparms(8)"
name: "bpqparms"
section: "8"
letter: "b"
url: "/docs/linux/man/8-bpqparms/"
description: "bpqparms – Configure BPQ ethernet devices."
---

<p>bpqparms – Configure BPQ ethernet devices.</p> <h2>SYNOPSIS</h2>
<pre><code>bpqparms device [-a ethaddr] [-d ethaddr] [-vV]</code></pre><h2>DESCRIPTION</h2>
<p><b>Bpqparms</b> allows the setting of the BPQ Ethernet options for a particular device. Each BPQ Ethernet device appears as a device named bpq0...bpqN which overlays the original Ethernet device, usually eth0...ethN. This device is an AX.25 device driver and allows AX.25 frames to be transmitted over an Ethernet to another machine using the same protocol. The default for the device is to send and receive BPQ Ethernet packets to the broadcast address. This program replaces the previous “axparms -dev” option.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a ethaddr</b></dt> 
<dd>Allows the setting of which ethernet address will be accepted by the BPQ Ethernet device.</dd> 
<dt><b>-d ethaddr</b></dt> 
<dd>If specified on its own, will set the destination ethernet address will be used for transmitting and for receiving of BPQ ethernet packets. An address of “broadcast” sets it to the ethernet broadcast address.</dd> 
<dt><b>-v</b></dt> 
<dd>Displays the version number.</dd> 
<dt><b>-V</b></dt> 
<dd>The original version messages.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/4-ax25/">ax25</a></b>(4), <b><a href="/docs/linux/man/5-axports/">axports</a></b>(5), <b><a href="/docs/linux/man/8-ifconfig/">ifconfig</a></b>(8).</p> <h2>AUTHOR</h2>
<p>Joerg Reuter DL1BKE &lt;jreuter@poboxes.com&gt;</p>
