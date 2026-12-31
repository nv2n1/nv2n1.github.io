---
title: "v3d_f(3)"
name: "v3d_f"
section: "3"
letter: "v"
url: "/docs/linux/man/3-v3d_f/"
description: "V3D_f – Floating point vertex structure used by 3d functions. Allegro game programming library."
---

<p>V3D_f – Floating point vertex structure used by 3d functions. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
typedef struct V3D_f</code></pre><h2>DESCRIPTION</h2>
<pre>   float x, y, z;       - position
   float u, v;          - texture map coordinates
   int c;               - color
   </pre>
<p>Like V3D but using float values instead of fixed ones. Read the description of polygon3d_f() for a description on how to obtain/use this structure.</p>
 <h2>SEE ALSO</h2>
<p><b>V3D</b>(3alleg4), <b>polygon3d_f</b>(3alleg4), <b>excamera</b>(3alleg4), <b>exscn3d</b>(3alleg4), <b>exzbuf</b>(3alleg4)</p>
