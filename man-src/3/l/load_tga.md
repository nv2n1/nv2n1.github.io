---

title: "load_tga(3)"
name: "load_tga"
section: "3"
letter: "l"
url: "/docs/linux/man/3-load_tga/"
description: "load_tga – Loads a TGA bitmap from a file. Allegro game programming library."
---

<p>load_tga – Loads a TGA bitmap from a file. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
BITMAP *load_tga(const char *filename, RGB *pal);</code></pre><h2>DESCRIPTION</h2>
<p>Loads a 256-color, 15-bit hicolor, 24-bit truecolor, or 32-bit truecolor+alpha TGA file.</p> <h2>RETURN VALUE</h2>
<p>Returns a pointer to the bitmap or NULL on error. Remember that you are responsible for destroying the bitmap when you are finished with it to avoid memory leaks.</p>
 <h2>SEE ALSO</h2>
<p><b>load_bitmap</b>(3alleg4)</p>
