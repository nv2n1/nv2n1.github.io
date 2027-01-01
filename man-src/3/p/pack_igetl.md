---
title: "pack_igetl(3)"
name: "pack_igetl"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pack_igetl/"
description: "pack_igetl – Like pack_getc(), but using 32-bit Intel byte ordering words. Allegro game programming library."
---

<p>pack_igetl – Like pack_getc(), but using 32-bit Intel byte ordering words. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
long pack_igetl(PACKFILE *f);</code></pre><h2>DESCRIPTION</h2>
<p>Like pack_getc, but reads a 32-bit long from a file, using Intel byte ordering (least significant byte first, a.k.a. little-endian).</p>
 <h2>SEE ALSO</h2>
<p><b>pack_getc</b>(3alleg4)</p>
