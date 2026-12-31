---

title: "get_palette(3)"
name: "get_palette"
section: "3"
letter: "g"
url: "/docs/linux/man/3-get_palette/"
description: "get_palette – Retrieves the entire palette of 256 colors. Allegro game programming library."
---

<p>get_palette – Retrieves the entire palette of 256 colors. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void get_palette(PALETTE p);</code></pre><h2>DESCRIPTION</h2>
<p>Retrieves the entire palette of 256 colors. You should provide an array of 256 RGB structures to store it in. Example:</p>

<pre>   PALETTE pal;
   ...
   get_palette(pal);</pre>
 <h2>SEE ALSO</h2>
<p><b>get_palette_range</b>(3alleg4), <b>get_color</b>(3alleg4), <b>set_palette</b>(3alleg4)</p>
