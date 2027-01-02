---
title: "s3d_pep_lines(3)"
name: "s3d_pep_lines"
section: "3"
letter: "s"
url: "/docs/linux/man/3-s3d_pep_lines/"
description: "s3d_pep_lines – rewrite lines"
---

<p>s3d_pep_lines – rewrite lines</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;s3d.h&gt;
int s3d_pep_lines(int object, const uint32_t *lbuf, uint16_t n);</code></pre><h2>DESCRIPTION</h2>
<p>Alter the latest n pushed lines. lbuf holds the values which are used to overwrite the old data, n entries with each 3 uint32_t specifying first, second vertex and material of each line.</p> <h2>AUTHOR</h2>
<p><b>Simon Wunderlich</b></p>
<p>Author of s3d</p>
