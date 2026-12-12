---
title: "blk_set_default_limits(9)"
name: "blk_set_default_limits"
section: "9"
letter: "b"
url: "/docs/linux/man/9-blk_set_default_limits/"
description: "blk_set_default_limits - reset limits to default values"
---

blk_set_default_limits - reset limits to default values

<h2>Synopsis</h2>

<pre><code>void blk_set_default_limits(struct queue_limits *lim);</code></pre>

<h2>Arguments</h2>

<i>lim</i>
<dl><dd>the queue_limits structure to reset</dd></dl>

<h2>Description</h2>

Returns a queue_limit struct to its default state.

<h2>Copyright</h2>


