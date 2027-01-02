---
title: "s3d_push_lines(3)"
name: "s3d_push_lines"
section: "3"
letter: "s"
url: "/docs/linux/man/3-s3d_push_lines/"
description: "s3d_push_lines – push many lines"
---

<p>s3d_push_lines – push many lines</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;s3d.h&gt;
int s3d_push_lines(int object, const uint32_t *lbuf, uint16_t n);</code></pre><h2>DESCRIPTION</h2>
<p>Pushing n lines on the line stack of the object, each lbuf has a size of n*3, each entry has the index number of the first vertex, second vertex and material number just as in s3d_push_line().</p> <h2>AUTHOR</h2>
<p><b>Simon Wunderlich</b></p>
<p>Author of s3d</p>
