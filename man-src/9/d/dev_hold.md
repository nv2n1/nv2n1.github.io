---
title: "dev_hold(9)"
name: "dev_hold"
section: "9"
letter: "d"
url: "/docs/linux/man/9-dev_hold/"
description: "dev_hold - get reference to device"
---

dev_hold - get reference to device

<h2>Synopsis</h2>

<pre><code>void dev_hold(struct net_device *dev);</code></pre>

<h2>Arguments</h2>

<i>dev</i>
<dl><dd>network device</dd></dl>

<h2>Description</h2>

Hold reference to device to keep it from being freed.

<h2>Copyright</h2>


