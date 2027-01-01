---
title: "bmp_unwrite_line(3)"
name: "bmp_unwrite_line"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bmp_unwrite_line/"
description: "bmp_unwrite_line – Direct access bank switching line release. Allegro game programming library."
---

<p>bmp_unwrite_line – Direct access bank switching line release. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void bmp_unwrite_line(BITMAP *bmp);</code></pre><h2>DESCRIPTION</h2>
<p>Releases the bitmap memory after you are finished with it. You only need to call this once at the end of a drawing operation, even if you have called bmp_write_line() or bmp_read_line() several times before it.</p>
 <h2>SEE ALSO</h2>
<p><b>exflame</b>(3alleg4), <b>exlights</b>(3alleg4)</p>
