---
title: "load_lbm(3)"
name: "load_lbm"
section: "3"
letter: "l"
url: "/docs/linux/man/3-load_lbm/"
description: "load_lbm – Loads an LBM bitmap from a file. Allegro game programming library."
---

<p>load_lbm – Loads an LBM bitmap from a file. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
BITMAP *load_lbm(const char *filename, RGB *pal);</code></pre><h2>DESCRIPTION</h2>
<p>Loads a 256-color IFF ILBM/PBM file.</p> <h2>RETURN VALUE</h2>
<p>Returns a pointer to the bitmap or NULL on error. Remember that you are responsible for destroying the bitmap when you are finished with it to avoid memory leaks.</p>
 <h2>SEE ALSO</h2>
<p><b>load_bitmap</b>(3alleg4)</p>
