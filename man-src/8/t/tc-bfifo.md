---
title: "tc-bfifo(8)"
name: "tc-bfifo"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tc-bfifo/"
description: "pfifo – Packet limited First In, First Out queue"
---

<p>pfifo – Packet limited First In, First Out queue</p>
<p>bfifo - Byte limited First In, First Out queue</p>
 <h2>SYNOPSIS</h2>
<p>tc qdisc ... add pfifo [ limit packets ]</p><p>tc qdisc ... add bfifo [ limit bytes ]</p><h2>DESCRIPTION</h2>
<p>The pfifo and bfifo qdiscs are unadorned First In, First Out queues. They are the simplest queues possible and therefore have no overhead. <b>pfifo</b> constrains the queue size as measured in packets. <b>bfifo</b> does so as measured in bytes.</p>
<p>Like all non-default qdiscs, they maintain statistics. This might be a reason to prefer pfifo or bfifo over the default.</p>
 <h2>ALGORITHM</h2>
<p>A list of packets is maintained, when a packet is enqueued it gets inserted at the tail of a list. When a packet needs to be sent out to the network, it is taken from the head of the list.</p>
<p>If the list is too long, no further packets are allowed on. This is called 'tail drop'.</p>
 <h2>PARAMETERS</h2>
<dl> 
<dt>limit</dt> 
<dd>Maximum queue size. Specified in bytes for bfifo, in packets for pfifo. For pfifo, defaults to the interface txqueuelen, as specified with <b><a href="/docs/linux/man/8-ip/">ip</a></b>(8). The range for this parameter is [0, UINT32_MAX]. <p>For bfifo, it defaults to the txqueuelen multiplied by the interface MTU. The range for this parameter is [0, UINT32_MAX] bytes.</p> <p>Note: The link layer header was considered when counting packets length.</p>  </dd>
</dl> <h2>OUTPUT</h2>
<p>The output of <b>tc -s qdisc ls</b> contains the limit, either in packets or in bytes, and the number of bytes and packets actually sent. An unsent and dropped packet only appears between braces and is not counted as 'Sent'.</p>
<p>In this example, the queue length is 100 packets, 45894 bytes were sent over 681 packets. No packets were dropped, and as the pfifo queue does not slow down packets, there were also no overlimits:</p>

<pre># tc -s qdisc ls dev eth0
qdisc pfifo 8001: dev eth0 limit 100p
 Sent 45894 bytes 681 pkts (dropped 0, overlimits 0)</pre>
<p>If a backlog occurs, this is displayed as well.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-tc/">tc</a></b>(8)</p>
 <h2>AUTHORS</h2>
<p>Alexey N. Kuznetsov, &lt;kuznet@ms2.inr.ac.ru&gt;</p>
<p>This manpage maintained by bert hubert &lt;ahu@ds9a.nl&gt;</p>
