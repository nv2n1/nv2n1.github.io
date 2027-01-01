---
title: "bmp_write_line(3)"
name: "bmp_write_line"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bmp_write_line/"
description: "bmp_write_line – Direct access bank switching line selection for writing. Allegro game programming library."
---

<p>bmp_write_line – Direct access bank switching line selection for writing. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
unsigned long bmp_write_line(BITMAP *bmp, int line);</code></pre><h2>DESCRIPTION</h2>
<p>Selects the line of a bitmap that you are going to draw onto.</p> <h2>RETURN VALUE</h2>
<p>Returns the address of the selected line for writing.</p>
 <h2>SEE ALSO</h2>
<p><b>exflame</b>(3alleg4), <b>exlights</b>(3alleg4)</p>
