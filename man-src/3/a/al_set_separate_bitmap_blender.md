---
title: "al_set_separate_bitmap_blender(3)"
name: "al_set_separate_bitmap_blender"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_set_separate_bitmap_blender/"
description: "al_set_separate_bitmap_blender – Allegro 5 API"
---

<p>al_set_separate_bitmap_blender – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
void al_set_separate_bitmap_blender(int op, int src, int dst, int alpha_op, int alpha_src, int alpha_dst)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Like al_set_bitmap_blender(3alleg5), but allows specifying a separate blending operation for the alpha channel. This is useful if your target bitmap also has an alpha channel and the two alpha channels need to be combined in a different way than the color components.</p> <h2>SINCE</h2>
<p>5.2.5</p> <p><i>[Unstable API]:</i> New API.</p> <h2>SEE ALSO</h2>
<p>al_set_bitmap_blender(3alleg5), al_reset_bitmap_blender(3alleg5)</p>
