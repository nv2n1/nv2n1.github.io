---

title: "is_compatible_font(3)"
name: "is_compatible_font"
section: "3"
letter: "i"
url: "/docs/linux/man/3-is_compatible_font/"
description: "is_compatible_font – Check if two fonts are of the same type. Allegro game programming library."
---

<p>is_compatible_font – Check if two fonts are of the same type. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int *is_compatible_font(FONT *f1, FONT *f2)</code></pre><h2>DESCRIPTION</h2>
<p>This function compares the two fonts, which you can use to find out if Allegro is capable of merging them.</p> <h2>RETURN VALUE</h2>
<p>Returns TRUE if the two fonts are of the same general type (both are color fonts or both are monochrome fonts, for instance).</p>
 <h2>SEE ALSO</h2>
<p><b>merge_fonts</b>(3alleg4), <b>is_trans_font</b>(3alleg4), <b>is_color_font</b>(3alleg4), <b>is_mono_font</b>(3alleg4)</p>
