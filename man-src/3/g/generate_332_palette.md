---

title: "generate_332_palette(3)"
name: "generate_332_palette"
section: "3"
letter: "g"
url: "/docs/linux/man/3-generate_332_palette/"
description: "generate_332_palette – Constructs a fake truecolor palette. Allegro game programming library."
---

<p>generate_332_palette – Constructs a fake truecolor palette. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void generate_332_palette(PALETTE pal);</code></pre><h2>DESCRIPTION</h2>
<p>Constructs a fake truecolor palette, using three bits for red and green and two for the blue. The load_bitmap() function fills the palette parameter with this if the file does not contain a palette itself (ie. you are reading a truecolor bitmap).</p>
 <h2>SEE ALSO</h2>
<p><b>generate_optimized_palette</b>(3alleg4), <b>set_color_depth</b>(3alleg4), <b>excolmap</b>(3alleg4), <b>exrgbhsv</b>(3alleg4), <b>extruec</b>(3alleg4), <b>exupdate</b>(3alleg4)</p>
