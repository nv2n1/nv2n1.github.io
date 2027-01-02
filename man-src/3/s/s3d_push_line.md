---
title: "s3d_push_line(3)"
name: "s3d_push_line"
section: "3"
letter: "s"
url: "/docs/linux/man/3-s3d_push_line/"
description: "s3d_push_line – push line"
---

<p>s3d_push_line – push line</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;s3d.h&gt;
int s3d_push_line(int object, uint32_t v1, uint32_t v2, uint32_t material);</code></pre><h2>DESCRIPTION</h2>
<p>Push one line on the line stack of the object. It takes 2 vertex-index-no, and one material material-index-no. as argument. If you have a lot of lines to push, use s3d_push_lines()</p> <h2>AUTHOR</h2>
<p><b>Simon Wunderlich</b></p>
<p>Author of s3d</p>
