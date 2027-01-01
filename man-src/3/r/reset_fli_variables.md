---
title: "reset_fli_variables(3)"
name: "reset_fli_variables"
section: "3"
letter: "r"
url: "/docs/linux/man/3-reset_fli_variables/"
description: "reset_fli_variables – Resets the bitmap and palette dirty global variables. Allegro game programming library."
---

<p>reset_fli_variables – Resets the bitmap and palette dirty global variables. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void reset_fli_variables();</code></pre><h2>DESCRIPTION</h2>
<p>Once you have done whatever you are going to do with the fli_bitmap and fli_palette, call this function to reset the fli_bmp_dirty_* and fli_pal_dirty_* variables.</p>
 <h2>SEE ALSO</h2>
<p><b>fli_bmp_dirty_from</b>(3alleg4), <b>fli_pal_dirty_from</b>(3alleg4)</p>
