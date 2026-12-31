---

title: "load_grx_font(3)"
name: "load_grx_font"
section: "3"
letter: "l"
url: "/docs/linux/man/3-load_grx_font/"
description: "load_grx_font – Loads a GRX format font. Allegro game programming library."
---

<p>load_grx_font – Loads a GRX format font. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
FONT *load_grx_font(const char *filename, RGB *pal, void *param)</code></pre><h2>DESCRIPTION</h2>
<p>Loads a GRX format font. You shouldn't normally call this routine directly.</p> <h2>RETURN VALUE</h2>
<p>Returns a pointer to the font or NULL on error. Remember that you are responsible for destroying the font when you are finished with it to avoid memory leaks.</p>
 <h2>SEE ALSO</h2>
<p><b>register_font_file_type</b>(3alleg4), <b>load_font</b>(3alleg4)</p>
