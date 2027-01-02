---
title: "s3d_delete_event(3)"
name: "s3d_delete_event"
section: "3"
letter: "s"
url: "/docs/linux/man/3-s3d_delete_event/"
description: "s3d_delete_event – delete event from stack"
---

<p>s3d_delete_event – delete event from stack</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;s3d.h&gt;
int s3d_delete_event(const struct s3d_evt *devt);</code></pre><h2>DESCRIPTION</h2>
<p>Deletes an event, the argument is the pointer to the event which is to be deleted (maybe obtained from s3d_find_event).</p> <h2>AUTHOR</h2>
<p><b>Simon Wunderlich</b></p>
<p>Author of s3d</p>
