---
title: "al_reset_clipping_rectangle(3)"
name: "al_reset_clipping_rectangle"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_reset_clipping_rectangle/"
description: "al_reset_clipping_rectangle – Allegro 5 API"
---

<p>al_reset_clipping_rectangle – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
void al_reset_clipping_rectangle(void)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Equivalent to calling `al_set_clipping_rectangle(0, 0, w, h)’ where <i>w</i> and <i>h</i> are the width and height of the target bitmap respectively.</p>
<p>Does nothing if there is no target bitmap.</p> <h2>SEE ALSO</h2>
<p>al_set_clipping_rectangle(3alleg5)</p> <h2>SINCE</h2>
<p>5.0.6, 5.1.0</p>
