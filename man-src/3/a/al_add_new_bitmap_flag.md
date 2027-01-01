---
title: "al_add_new_bitmap_flag(3)"
name: "al_add_new_bitmap_flag"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_add_new_bitmap_flag/"
description: "al_add_new_bitmap_flag – Allegro 5 API"
---

<p>al_add_new_bitmap_flag – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
void al_add_new_bitmap_flag(int flag)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>A convenience function which does the same as</p>
<dl> 
 
<dd> <pre>al_set_new_bitmap_flags(al_get_new_bitmap_flags() | flag);
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p>al_set_new_bitmap_flags(3alleg5), al_get_new_bitmap_flags(3alleg5), al_get_bitmap_flags(3alleg5)</p>
