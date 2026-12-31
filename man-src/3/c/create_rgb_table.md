---

title: "create_rgb_table(3)"
name: "create_rgb_table"
section: "3"
letter: "c"
url: "/docs/linux/man/3-create_rgb_table/"
description: "create_rgb_table – Generates an RGB mapping table with lookup data for a palette. Allegro game programming library."
---

<p>create_rgb_table – Generates an RGB mapping table with lookup data for a palette. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void create_rgb_table(RGB_MAP *table, const PALETTE pal, void (*callback)(int pos));</code></pre><h2>DESCRIPTION</h2>
<p>Fills the specified RGB mapping table with lookup data for the specified palette. If the callback function is not NULL, it will be called 256 times during the calculation, allowing you to display a progress indicator. Example:</p>

<pre>   RGB_MAP rgb_table;
   
   create_rgb_table(&amp;rgb_table, palette, NULL);
   rgb_map = &amp;rgb_table;</pre>
 <h2>SEE ALSO</h2>
<p><b>rgb_map</b>(3alleg4), <b>ex3d</b>(3alleg4), <b>excolmap</b>(3alleg4), <b>exrgbhsv</b>(3alleg4), <b>exshade</b>(3alleg4), <b>extrans</b>(3alleg4)</p>
