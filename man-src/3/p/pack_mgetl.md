---
title: "pack_mgetl(3)"
name: "pack_mgetl"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pack_mgetl/"
description: "pack_mgetl – Like pack_getc(), but using 32-bit Motorola byte ordering words. Allegro game programming library."
---

<p>pack_mgetl – Like pack_getc(), but using 32-bit Motorola byte ordering words. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
long pack_mgetl(PACKFILE *f);</code></pre><h2>DESCRIPTION</h2>
<p>Like pack_getc, but reads a 32-bit long from a file, using Motorola byte ordering (most significant byte first, a.k.a. big-endian).</p>
 <h2>SEE ALSO</h2>
<p><b>pack_getc</b>(3alleg4)</p>
