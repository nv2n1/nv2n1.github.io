---
title: "s3d_find_event(3)"
name: "s3d_find_event"
section: "3"
letter: "s"
url: "/docs/linux/man/3-s3d_find_event/"
description: "s3d_find_event – find eevnt on stack"
---

<p>s3d_find_event – find eevnt on stack</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;s3d.h&gt;
struct s3d_evt *s3d_find_event(uint8_t event);</code></pre><h2>DESCRIPTION</h2>
<p>Finds the latest occurrence of an event, giving the event type as argument. Returns a pointer to struct s3d_evt.</p> <h2>AUTHOR</h2>
<p><b>Simon Wunderlich</b></p>
<p>Author of s3d</p>
