---
title: "compiled_sprite(3)"
name: "compiled_sprite"
section: "3"
letter: "c"
url: "/docs/linux/man/3-compiled_sprite/"
description: "COMPILED_SPRITE – Stores the contents of a compiled sprite. Allegro game programming library."
---

<p>COMPILED_SPRITE – Stores the contents of a compiled sprite. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
typedef struct COMPILED_SPRITE</code></pre><h2>DESCRIPTION</h2>
<pre>   short planar;        - set if it's a planar (mode-X) sprite
   short color_depth;   - color depth of the image
   short w, h;          - size of the sprite
   </pre>
<p>Compiled sprites are stored as actual machine code instructions that draw a specific image onto a bitmap, using mov instructions with immediate data values. Read chapter &quot;Compiled sprites&quot; for a description of the restrictions and how to obtain/use this structure.</p>
 <h2>SEE ALSO</h2>
<p><b>get_compiled_sprite</b>(3alleg4), <b>BITMAP</b>(3alleg4), <b>RLE_SPRITE</b>(3alleg4)</p>
