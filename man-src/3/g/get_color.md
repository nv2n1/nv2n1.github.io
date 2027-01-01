---
title: "get_color(3)"
name: "get_color"
section: "3"
letter: "g"
url: "/docs/linux/man/3-get_color/"
description: "get_color – Retrieves the specified palette entry. Allegro game programming library."
---

<p>get_color – Retrieves the specified palette entry. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void get_color(int index, RGB *p);</code></pre><h2>DESCRIPTION</h2>
<p>Retrieves the specified palette entry. Example:</p>

<pre>   RGB color;
   ...
   get_color(11, &amp;color);</pre>
 <h2>SEE ALSO</h2>
<p><b>get_palette</b>(3alleg4), <b>set_color</b>(3alleg4)</p>
