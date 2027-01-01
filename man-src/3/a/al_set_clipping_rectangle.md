---
title: "al_set_clipping_rectangle(3)"
name: "al_set_clipping_rectangle"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_set_clipping_rectangle/"
description: "al_set_clipping_rectangle – Allegro 5 API"
---

<p>al_set_clipping_rectangle – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
void al_set_clipping_rectangle(int x, int y, int width, int height)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Set the region of the target bitmap or display that pixels get clipped to. The default is to clip pixels to the entire bitmap.</p> <h2>SEE ALSO</h2>
<p>al_get_clipping_rectangle(3alleg5), al_reset_clipping_rectangle(3alleg5)</p>
