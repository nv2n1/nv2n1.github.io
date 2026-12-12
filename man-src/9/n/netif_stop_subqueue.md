---
title: "netif_stop_subqueue(9)"
name: "netif_stop_subqueue"
section: "9"
letter: "n"
url: "/docs/linux/man/9-netif_stop_subqueue/"
description: "netif_stop_subqueue - stop sending packets on subqueue"
---

netif_stop_subqueue - stop sending packets on subqueue

<h2>Synopsis</h2>

<pre><code>void netif_stop_subqueue(struct net_device *dev, u16 queue_index);</code></pre>

<h2>Arguments</h2>

<i>dev</i>
<dl><dd>network device</dd></dl>
 

 <i>queue_index</i>
<dl><dd>sub queue index</dd></dl>

<h2>Description</h2>

Stop individual transmit queue of a device with multiple transmit queues.

<h2>Copyright</h2>


