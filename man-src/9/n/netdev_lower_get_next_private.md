---
title: "netdev_lower_get_next_private(9)"
name: "netdev_lower_get_next_private"
section: "9"
letter: "n"
url: "/docs/linux/man/9-netdev_lower_get_next_private/"
description: "netdev_lower_get_next_private - Get the next ->private from the lower neighbour list"
---

netdev_lower_get_next_private - Get the next -&gt;private from the lower neighbour list

<h2>Synopsis</h2>

<pre><code>void *netdev_lower_get_next_private(struct net_device *dev, struct list_head **iter);</code></pre>

<h2>Arguments</h2>

<i>dev</i>
<dl><dd>device</dd></dl>
 

 <i>iter</i>
<dl><dd>list_head ** of the current position</dd></dl>

<h2>Description</h2>

Gets the next netdev_adjacent-&gt;private from the dev's lower neighbour list, starting from iter position. The caller must hold either hold the RTNL lock or its own locking that guarantees that the neighbour lower list will remain unchanged.

<h2>Copyright</h2>


