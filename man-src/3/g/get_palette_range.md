---
title: "get_palette_range(3)"
name: "get_palette_range"
section: "3"
letter: "g"
url: "/docs/linux/man/3-get_palette_range/"
description: "get_palette_range – Retrieves a specific palette range. Allegro game programming library."
---

<p>get_palette_range – Retrieves a specific palette range. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void get_palette_range(PALETTE p, int from, int to);</code></pre><h2>DESCRIPTION</h2>
<p>Retrieves the palette entries between from and to (inclusive: pass 0 and 255 to get the entire palette).</p>
 <h2>SEE ALSO</h2>
<p><b>get_palette</b>(3alleg4), <b>set_palette_range</b>(3alleg4)</p>
