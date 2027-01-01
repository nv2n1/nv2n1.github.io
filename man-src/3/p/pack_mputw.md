---
title: "pack_mputw(3)"
name: "pack_mputw"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pack_mputw/"
description: "pack_mputw – Like pack_putc(), but using 16-bit Motorola byte ordering words. Allegro game programming library."
---

<p>pack_mputw – Like pack_putc(), but using 16-bit Motorola byte ordering words. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int pack_mputw(int c, PACKFILE *f);</code></pre><h2>DESCRIPTION</h2>
<p>Like pack_putc, but writes a 16-bit word to a file, using Motorola byte ordering (most significant byte first, a.k.a. big-endian).</p>
 <h2>SEE ALSO</h2>
<p><b>pack_putc</b>(3alleg4)</p>
