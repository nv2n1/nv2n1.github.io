---
title: "s3d_ignore_callback(3)"
name: "s3d_ignore_callback"
section: "3"
letter: "s"
url: "/docs/linux/man/3-s3d_ignore_callback/"
description: "s3d_ignore_callback – ignores an event"
---

<p>s3d_ignore_callback – ignores an event</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;s3d.h&gt;
void s3d_ignore_callback(uint8_t event);</code></pre><h2>DESCRIPTION</h2>
<p>Sets the callback on ignore, that means it won't be queued up for later use. An incoming event of this type will simply be skipped.</p> <h2>AUTHOR</h2>
<p><b>Simon Wunderlich</b></p>
<p>Author of s3d</p>
