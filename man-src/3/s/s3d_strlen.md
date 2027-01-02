---
title: "s3d_strlen(3)"
name: "s3d_strlen"
section: "3"
letter: "s"
url: "/docs/linux/man/3-s3d_strlen/"
description: "s3d_strlen – get rendered string size"
---

<p>s3d_strlen – get rendered string size</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;s3d.h&gt;
float s3d_strlen(const char *str);</code></pre><h2>DESCRIPTION</h2>
<p>Returns the length of the string if it were rendered with the currently selected font. That might be useful to estimate the size used for a text and render the background or bounding box before inserting the text.</p> <h2>AUTHOR</h2>
<p><b>Simon Wunderlich</b></p>
<p>Author of s3d</p>
