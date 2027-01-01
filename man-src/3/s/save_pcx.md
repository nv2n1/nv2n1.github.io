---
title: "save_pcx(3)"
name: "save_pcx"
section: "3"
letter: "s"
url: "/docs/linux/man/3-save_pcx/"
description: "save_pcx – Saves a bitmap into a PCX file. Allegro game programming library."
---

<p>save_pcx – Saves a bitmap into a PCX file. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int save_pcx(const char *filename, BITMAP *bmp, const RGB *pal);</code></pre><h2>DESCRIPTION</h2>
<p>Writes a bitmap into a 256-color or 24-bit truecolor PCX file.</p> <h2>RETURN VALUE</h2>
<p>Returns non-zero on error.</p>
 <h2>SEE ALSO</h2>
<p><b>save_bitmap</b>(3alleg4)</p>
