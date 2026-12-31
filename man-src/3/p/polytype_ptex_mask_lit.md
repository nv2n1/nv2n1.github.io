---
title: "polytype_ptex_mask_lit(3)"
name: "polytype_ptex_mask_lit"
section: "3"
letter: "p"
url: "/docs/linux/man/3-polytype_ptex_mask_lit/"
description: "POLYTYPE_ATEX_MASK_LIT, POLYTYPE_PTEX_MASK_LIT – Polygon rendering mode type Allegro game programming library."
---

<p>POLYTYPE_ATEX_MASK_LIT, POLYTYPE_PTEX_MASK_LIT – Polygon rendering mode type Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
#define POLYTYPE_ATEX_MASK_LIT
#define POLYTYPE_PTEX_MASK_LIT</code></pre><h2>DESCRIPTION</h2>
<p>Like POLYTYPE_ATEX_LIT and POLYTYPE_PTEX_LIT, but zero texture map pixels are skipped, allowing parts of the texture map to be transparent.</p>
 <h2>SEE ALSO</h2>
<p><b>polygon3d</b>(3alleg4), <b>POLYTYPE_ATEX_LIT</b>(3alleg4), <b>POLYTYPE_PTEX_LIT</b>(3alleg4), <b>ex3d</b>(3alleg4)</p>
