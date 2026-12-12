---
title: "netdev_all_lower_get_next(9)"
name: "netdev_all_lower_get_next"
section: "9"
letter: "n"
url: "/docs/linux/man/9-netdev_all_lower_get_next/"
description: "netdev_all_lower_get_next - Get the next device from all lower neighbour list"
---

netdev_all_lower_get_next - Get the next device from all lower neighbour list

<h2>Synopsis</h2>

<pre><code>struct net_device *netdev_all_lower_get_next(struct net_device *dev, struct list_head **iter);</code></pre>

<h2>Arguments</h2>

<i>dev</i>
<dl><dd>device</dd></dl>
 

 <i>iter</i>
<dl><dd>list_head ** of the current position</dd></dl>

<h2>Description</h2>

Gets the next netdev_adjacent from the dev's all lower neighbour list, starting from iter position. The caller must hold RTNL lock or its own locking that guarantees that the neighbour all lower list will remain unchanged.

<h2>Copyright</h2>


