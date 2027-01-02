---
title: "s3d_process_stack(3)"
name: "s3d_process_stack"
section: "3"
letter: "s"
url: "/docs/linux/man/3-s3d_process_stack/"
description: "s3d_process_stack – process all events on stack"
---

<p>s3d_process_stack – process all events on stack</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;s3d.h&gt;
void s3d_process_stack(void);</code></pre><h2>DESCRIPTION</h2>
<p>This function goes through all function of the event-stack and will call functions. this is useful when you define a new function but still have a lot of events of this type on the stack.</p>
<p>Deprecated</p>
<p>This is probably obsolete</p> <h2>AUTHOR</h2>
<p><b>Simon Wunderlich</b></p>
<p>Author of s3d</p>
