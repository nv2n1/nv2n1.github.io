---
title: "al_grab_mouse(3)"
name: "al_grab_mouse"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_grab_mouse/"
description: "al_grab_mouse – Allegro 5 API"
---

<p>al_grab_mouse – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
bool al_grab_mouse(ALLEGRO_DISPLAY *display)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Confine the mouse cursor to the given display. The mouse cursor can only be confined to one display at a time.</p>
<p>Returns true if successful, otherwise returns false. Do not assume that the cursor will remain confined until you call al_ungrab_mouse(3alleg5). It may lose the confined status at any time for other reasons.</p> <p><i>Note:</i> not yet implemented on Mac OS X.</p> <h2>SEE ALSO</h2>
<p>al_ungrab_mouse(3alleg5)</p>
