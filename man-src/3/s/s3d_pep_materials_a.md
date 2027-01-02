---
title: "s3d_pep_materials_a(3)"
name: "s3d_pep_materials_a"
section: "3"
letter: "s"
url: "/docs/linux/man/3-s3d_pep_materials_a/"
description: "s3d_pep_materials_a – rewrite materials with alpha"
---

<p>s3d_pep_materials_a – rewrite materials with alpha</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;s3d.h&gt;
int s3d_pep_materials_a(int object, const float *mbuf, uint16_t n);</code></pre><h2>DESCRIPTION</h2>
<p>Alters the last n pushed materials. See s3d_push_materials_a() for more information how mbuf should look like. Use s3d_pep_material_a() if you only want to alter the latest material.</p> <h2>AUTHOR</h2>
<p><b>Simon Wunderlich</b></p>
<p>Author of s3d</p>
