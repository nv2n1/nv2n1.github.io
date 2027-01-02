---
title: "s3d_load_line_normals(3)"
name: "s3d_load_line_normals"
section: "3"
letter: "s"
url: "/docs/linux/man/3-s3d_load_line_normals/"
description: "s3d_load_line_normals – add normals to line"
---

<p>s3d_load_line_normals – add normals to line</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;s3d.h&gt;
int s3d_load_line_normals(int object, const float *nbuf, uint32_t start, uint16_t n);</code></pre><h2>DESCRIPTION</h2>
<p>Just as s3d_pep_line_normals(), with the difference you won't alter the latest n lines but n lines starting with index start.</p> <h2>AUTHOR</h2>
<p><b>Simon Wunderlich</b></p>
<p>Author of s3d</p>
