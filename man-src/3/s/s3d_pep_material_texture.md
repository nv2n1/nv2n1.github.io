---
title: "s3d_pep_material_texture(3)"
name: "s3d_pep_material_texture"
section: "3"
letter: "s"
url: "/docs/linux/man/3-s3d_pep_material_texture/"
description: "s3d_pep_material_texture – add texture to material"
---

<p>s3d_pep_material_texture – add texture to material</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;s3d.h&gt;
int s3d_pep_material_texture(int object, uint32_t tex);</code></pre><h2>DESCRIPTION</h2>
<p>Assign the latest material a texture referenced by the index tex. Of course, you will have pushed this texture with s3d_push_texture()</p> <h2>AUTHOR</h2>
<p><b>Simon Wunderlich</b></p>
<p>Author of s3d</p>
