---
title: "rle_sprite(3)"
name: "rle_sprite"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rle_sprite/"
description: "RLE_SPRITE – Stores the contents of an RLE sprite. Allegro game programming library."
---

<p>RLE_SPRITE – Stores the contents of an RLE sprite. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
typedef struct RLE_SPRITE</code></pre><h2>DESCRIPTION</h2>
<pre>   int w, h;           - width and height in pixels
   int color_depth;    - color depth of the image
   </pre>
<p>RLE sprites store the image in a simple run-length encoded format, where repeated zero pixels are replaced by a single length count, and strings of non-zero pixels are preceded by a counter giving the length of the solid run. Read chapter &quot;RLE sprites&quot; for a description of the restrictions and how to obtain/use this structure.</p>
 <h2>SEE ALSO</h2>
<p><b>get_rle_sprite</b>(3alleg4), <b>BITMAP</b>(3alleg4), <b>COMPILED_SPRITE</b>(3alleg4)</p>
