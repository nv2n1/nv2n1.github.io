---
title: "netif_device_attach(9)"
name: "netif_device_attach"
section: "9"
letter: "n"
url: "/docs/linux/man/9-netif_device_attach/"
description: "netif_device_attach - mark device as attached"
---

netif_device_attach - mark device as attached

<h2>Synopsis</h2>

<pre><code>void netif_device_attach(struct net_device *dev);</code></pre>

<h2>Arguments</h2>

<i>dev</i>
<dl><dd>network device</dd></dl>

<h2>Description</h2>

Mark device as attached from system and restart if needed.

<h2>Copyright</h2>


