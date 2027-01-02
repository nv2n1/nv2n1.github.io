---
title: "s3d_pop_event(3)"
name: "s3d_pop_event"
section: "3"
letter: "s"
url: "/docs/linux/man/3-s3d_pop_event/"
description: "s3d_pop_event – pop event from stack"
---

<p>s3d_pop_event – pop event from stack</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;s3d.h&gt;
struct s3d_evt *s3d_pop_event(void);</code></pre><h2>DESCRIPTION</h2>
<p>Pops the latest event from the stack. Don't forget to free() both the event and its buffer! Returns a pointer to struct s3d_evt.</p> <h2>AUTHOR</h2>
<p><b>Simon Wunderlich</b></p>
<p>Author of s3d</p>
