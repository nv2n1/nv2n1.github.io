---
title: "s3d_push_materials_a(3)"
name: "s3d_push_materials_a"
section: "3"
letter: "s"
url: "/docs/linux/man/3-s3d_push_materials_a/"
description: "s3d_push_materials_a – push many materials"
---

<p>s3d_push_materials_a – push many materials</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;s3d.h&gt;
int s3d_push_materials_a(int object, const float *mbuf, uint16_t n);</code></pre><h2>DESCRIPTION</h2>
<p>Pushes a buffer of materials. Those materials are in the format float[n*12], with</p>
<p>mbuf[n*12 + 0-3] - ambience</p>
<p>mbuf[n*12 + 4-7] - specular</p>
<p>mbuf[n *12 + 8-11] - diffusion values</p>
<p>of each entry. n is the number of materials pushed. The values are in the order r,g,b,a. If you only want to push one material, use the more easy s3d_push_material_a() function.</p>
 <pre> // each line has r,g,b,a value
 float bla[24]=
         {1, 0, 0, 1,
          1, 0, 0, 1,
          1, 0, 0, 1,
          0, 1, 1, 1,
          0, 1, 1, 1,
          0, 1, 1, 1};
 s3d_push_materials_a(object, bla, 2); // push a red and a cyan material</pre> <h2>AUTHOR</h2>
<p><b>Simon Wunderlich</b></p>
<p>Author of s3d</p>
