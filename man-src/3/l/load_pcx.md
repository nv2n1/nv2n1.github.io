---

title: "load_pcx(3)"
name: "load_pcx"
section: "3"
letter: "l"
url: "/docs/linux/man/3-load_pcx/"
description: "load_pcx – Loads a PCX bitmap from a file. Allegro game programming library."
---

<p>load_pcx – Loads a PCX bitmap from a file. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
BITMAP *load_pcx(const char *filename, RGB *pal);</code></pre><h2>DESCRIPTION</h2>
<p>Loads a 256-color or 24-bit truecolor PCX file.</p> <h2>RETURN VALUE</h2>
<p>Returns a pointer to the bitmap or NULL on error. Remember that you are responsible for destroying the bitmap when you are finished with it to avoid memory leaks.</p>
 <h2>SEE ALSO</h2>
<p><b>load_bitmap</b>(3alleg4), <b>expackf</b>(3alleg4), <b>exscale</b>(3alleg4)</p>
