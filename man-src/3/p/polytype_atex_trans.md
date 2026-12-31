---
title: "polytype_atex_trans(3)"
name: "polytype_atex_trans"
section: "3"
letter: "p"
url: "/docs/linux/man/3-polytype_atex_trans/"
description: "POLYTYPE_ATEX_TRANS, POLYTYPE_PTEX_TRANS – Polygon rendering mode type Allegro game programming library."
---

<p>POLYTYPE_ATEX_TRANS, POLYTYPE_PTEX_TRANS – Polygon rendering mode type Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
#define POLYTYPE_ATEX_TRANS
#define POLYTYPE_PTEX_TRANS</code></pre><h2>DESCRIPTION</h2>
<p>Render translucent textures. All the general rules for drawing translucent things apply. However, these modes have a major limitation: they only work with memory bitmaps or linear frame buffers (not with banked frame buffers). Don't even try, they do not check and your program will die horribly (or at least draw wrong things).</p>
 <h2>SEE ALSO</h2>
<p><b>polygon3d</b>(3alleg4), <b>ex3d</b>(3alleg4)</p>
