---

title: "fli_bmp_dirty_from(3)"
name: "fli_bmp_dirty_from"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fli_bmp_dirty_from/"
description: "fli_bmp_dirty_from, fli_bmp_dirty_to – Indicate which parts of the image have changed. Allegro game programming library."
---

<p>fli_bmp_dirty_from, fli_bmp_dirty_to – Indicate which parts of the image have changed. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
extern int fli_bmp_dirty_from;
extern int fli_bmp_dirty_to;</code></pre><h2>DESCRIPTION</h2>
<p>These variables are set by next_fli_frame() to indicate which part of the fli_bitmap has changed since the last call to reset_fli_variables(). If fli_bmp_dirty_from is greater than fli_bmp_dirty_to, the bitmap has not changed, otherwise lines fli_bmp_dirty_from to fli_bmp_dirty_to (inclusive) have altered. You can use these when copying the fli_bitmap onto the screen, to avoid moving data unnecessarily. Example:</p>

<pre>   if (fli_bmp_dirty_from &lt;= fli_bmp_dirty_to)
      blit(fli_bitmap, screen, 0, fli_bmp_dirty_from,
           0, fli_bmp_dirty_from, fli_bitmap-&gt;w,
           fli_bmp_dirty_to - fli_bmp_dirty_from + 1);</pre>
 <h2>SEE ALSO</h2>
<p><b>fli_bitmap</b>(3alleg4), <b>reset_fli_variables</b>(3alleg4)</p>
