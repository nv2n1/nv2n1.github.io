---
title: "al_set_bitmap_blender(3)"
name: "al_set_bitmap_blender"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_set_bitmap_blender/"
description: "al_set_bitmap_blender – Allegro 5 API"
---

<p>al_set_bitmap_blender – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
void al_set_bitmap_blender(int op, int src, int dest)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Sets the function to use for blending when rendering to the target bitmap. If no blender is set for a given bitmap at draw time, the values set for al_set_blender(3alleg5)/al_set_separate_blender(3alleg5) are used instead.</p>
<p>To use separate functions for chroma (RGB) and alpha channels, use al_set_separate_bitmap_blender(3alleg5).</p>
<p>See al_set_blender(3alleg5) for more information about how blending works.</p> <h2>SEE ALSO</h2>
<p>al_set_separate_bitmap_blender(3alleg5), al_reset_bitmap_blender(3alleg5)</p> <h2>SINCE</h2>
<p>5.2.5</p> <p><i>[Unstable API]:</i> New API.</p>
