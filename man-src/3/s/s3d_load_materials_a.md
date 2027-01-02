---
title: "s3d_load_materials_a(3)"
name: "s3d_load_materials_a"
section: "3"
letter: "s"
url: "/docs/linux/man/3-s3d_load_materials_a/"
description: "s3d_load_materials_a – add materials with alpha to polygons"
---

<p>s3d_load_materials_a – add materials with alpha to polygons</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;s3d.h&gt;
int s3d_load_materials_a(int object, const float *mbuf, uint32_t start, uint16_t n);</code></pre><h2>DESCRIPTION</h2>
<p>Loads n materials starting from index position start into the material stack. See s3d_push_materials_a for more information about the values in mbuf.</p> <h2>AUTHOR</h2>
<p><b>Simon Wunderlich</b></p>
<p>Author of s3d</p>
