---
title: "v3d(3)"
name: "v3d"
section: "3"
letter: "v"
url: "/docs/linux/man/3-v3d/"
description: "V3D – Fixed point vertex structure used by 3d functions. Allegro game programming library."
---

<p>V3D – Fixed point vertex structure used by 3d functions. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
typedef struct V3D</code></pre><h2>DESCRIPTION</h2>
<pre>   fixed x, y, z;       - position
   fixed u, v;          - texture map coordinates
   int c;               - color
   </pre>
<p>A vertex structure used by polygon3d and other polygon rendering functions. Read the description of polygon3d() for a description on how to obtain/use this structure.</p>
 <h2>SEE ALSO</h2>
<p><b>V3D_f</b>(3alleg4), <b>polygon3d</b>(3alleg4), <b>ex3d</b>(3alleg4)</p>
