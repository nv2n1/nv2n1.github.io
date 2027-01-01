---
title: "pack_mputl(3)"
name: "pack_mputl"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pack_mputl/"
description: "pack_mputl – Like pack_putc(), but using 32-bit Motorola byte ordering words. Allegro game programming library."
---

<p>pack_mputl – Like pack_putc(), but using 32-bit Motorola byte ordering words. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
long pack_mputl(long c, PACKFILE *f);</code></pre><h2>DESCRIPTION</h2>
<p>Like pack_putc, but writes a 32-bit long to a file, using Motorola byte ordering (most significant byte first, a.k.a. big-endian).</p>
 <h2>SEE ALSO</h2>
<p><b>pack_putc</b>(3alleg4)</p>
