---
title: "s3d_pep_material_a(3)"
name: "s3d_pep_material_a"
section: "3"
letter: "s"
url: "/docs/linux/man/3-s3d_pep_material_a/"
description: "s3d_pep_material_a – rewrite material with alpha"
---

<p>s3d_pep_material_a – rewrite material with alpha</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;s3d.h&gt;
int s3d_pep_material_a(int object, float amb_r, float amb_g, float amb_b, float amb_a, float spec_r, float spec_g, float spec_b, float spec_a, float diff_r, float diff_g, float diff_b, float diff_a);</code></pre><h2>DESCRIPTION</h2>
<p>Overwriting the latest pushed material, overwriting the current value with the specified one, with alpha value in contrast to s3d_pep_material See s3d_push_materials_a if you want to pep more materials.</p> <h2>AUTHOR</h2>
<p><b>Simon Wunderlich</b></p>
<p>Author of s3d</p>
