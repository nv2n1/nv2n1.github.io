---
title: "al_destroy_display(3)"
name: "al_destroy_display"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_destroy_display/"
description: "al_destroy_display – Allegro 5 API"
---

<p>al_destroy_display – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
void al_destroy_display(ALLEGRO_DISPLAY *display)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Destroy a display.</p>
<p>If the target bitmap of the calling thread is tied to the display, then it implies a call to “al_set_target_bitmap(NULL);” before the display is destroyed.</p>
<p>That special case notwithstanding, you should make sure no threads are currently targeting a bitmap which is tied to the display before you destroy it.</p> <h2>SEE ALSO</h2>
<p>al_set_target_bitmap(3alleg5)</p>
