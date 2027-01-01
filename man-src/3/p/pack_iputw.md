---
title: "pack_iputw(3)"
name: "pack_iputw"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pack_iputw/"
description: "pack_iputw – Like pack_putc(), but using 16-bit Intel byte ordering words. Allegro game programming library."
---

<p>pack_iputw – Like pack_putc(), but using 16-bit Intel byte ordering words. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int pack_iputw(int c, PACKFILE *f);</code></pre><h2>DESCRIPTION</h2>
<p>Like pack_putc, but writes a 16-bit word to a file, using Intel byte ordering (least significant byte first, a.k.a. little-endian).</p>
 <h2>SEE ALSO</h2>
<p><b>pack_putc</b>(3alleg4)</p>
