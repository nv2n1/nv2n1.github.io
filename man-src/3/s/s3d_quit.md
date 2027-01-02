---
title: "s3d_quit(3)"
name: "s3d_quit"
section: "3"
letter: "s"
url: "/docs/linux/man/3-s3d_quit/"
description: "s3d_quit – shutdown s3d library"
---

<p>s3d_quit – shutdown s3d library</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;s3d.h&gt;
int s3d_quit(void);</code></pre><h2>DESCRIPTION</h2>
<p>Closes the connection and clears the event-stack. It can also be used to leave the s3d_mainloop().</p> <h2>AUTHOR</h2>
<p><b>Simon Wunderlich</b></p>
<p>Author of s3d</p>
