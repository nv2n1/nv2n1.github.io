---
title: "s3d_pep_vertices(3)"
name: "s3d_pep_vertices"
section: "3"
letter: "s"
url: "/docs/linux/man/3-s3d_pep_vertices/"
description: "s3d_pep_vertices – rewrite lines"
---

<p>s3d_pep_vertices – rewrite lines</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;s3d.h&gt;
int s3d_pep_vertices(int object, const float *vbuf, uint16_t n);</code></pre><h2>DESCRIPTION</h2>
<p>Alter the latest n pushed vertex. vbuf holds the values which are used to overwrite the old data, n entries with each 3 floats specifying x,y,z of the vertices.</p> <h2>AUTHOR</h2>
<p><b>Simon Wunderlich</b></p>
<p>Author of s3d</p>
