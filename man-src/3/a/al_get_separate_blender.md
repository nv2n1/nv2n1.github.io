---
title: "al_get_separate_blender(3)"
name: "al_get_separate_blender"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_get_separate_blender/"
description: "al_get_separate_blender – Allegro 5 API"
---

<p>al_get_separate_blender – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
void al_get_separate_blender(int *op, int *src, int *dst,
   int *alpha_op, int *alpha_src, int *alpha_dst)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Returns the active blender for the current thread. You can pass NULL for values you are not interested in.</p> <h2>SEE ALSO</h2>
<p>al_set_separate_blender(3alleg5), al_get_blender(3alleg5)</p>
