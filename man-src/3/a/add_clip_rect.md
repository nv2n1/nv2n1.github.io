---

title: "add_clip_rect(3)"
name: "add_clip_rect"
section: "3"
letter: "a"
url: "/docs/linux/man/3-add_clip_rect/"
description: "add_clip_rect – Intersects a bitmap's clipping rectangle with the given area. Allegro game programming library."
---

<p>add_clip_rect – Intersects a bitmap's clipping rectangle with the given area. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void add_clip_rect(BITMAP *bitmap, int x1, int y1, int x2, int y2);</code></pre><h2>DESCRIPTION</h2>
<p>Sets the clipping rectangle of the specified bitmap as the intersection of its current clipping rectangle and the rectangle described by the four coordinates.</p>
 <h2>SEE ALSO</h2>
<p><b>set_clip_rect</b>(3alleg4), <b>get_clip_rect</b>(3alleg4), <b>set_clip_state</b>(3alleg4), <b>get_clip_state</b>(3alleg4)</p>
