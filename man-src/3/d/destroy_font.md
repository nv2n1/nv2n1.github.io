---

title: "destroy_font(3)"
name: "destroy_font"
section: "3"
letter: "d"
url: "/docs/linux/man/3-destroy_font/"
description: "destroy_font – Frees the memory being used by a font structure. Allegro game programming library."
---

<p>destroy_font – Frees the memory being used by a font structure. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void destroy_font(FONT *f);</code></pre><h2>DESCRIPTION</h2>
<p>Frees the memory being used by a font structure. Don't use this on the default global Allegro font or any text routines using it could crash. You should use this only on fonts you have loaded manually after you are done with them, to prevent memory leaks in your program.</p>
 <h2>SEE ALSO</h2>
<p><b>load_datafile_object</b>(3alleg4), <b>load_font</b>(3alleg4), <b>exfont</b>(3alleg4)</p>
