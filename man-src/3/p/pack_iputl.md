---
title: "pack_iputl(3)"
name: "pack_iputl"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pack_iputl/"
description: "pack_iputl – Like pack_putc(), but using 32-bit Intel byte ordering words. Allegro game programming library."
---

<p>pack_iputl – Like pack_putc(), but using 32-bit Intel byte ordering words. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
long pack_iputl(long c, PACKFILE *f);</code></pre><h2>DESCRIPTION</h2>
<p>Like pack_putc, but writes a 32-bit long to a file, using Intel byte ordering (least significant byte first, a.k.a. little-endian).</p>
 <h2>SEE ALSO</h2>
<p><b>pack_putc</b>(3alleg4)</p>
