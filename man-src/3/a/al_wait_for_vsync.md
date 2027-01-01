---
title: "al_wait_for_vsync(3)"
name: "al_wait_for_vsync"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_wait_for_vsync/"
description: "al_wait_for_vsync – Allegro 5 API"
---

<p>al_wait_for_vsync – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
bool al_wait_for_vsync(void)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Wait for the beginning of a vertical retrace. Some driver/card/monitor combinations may not be capable of this.</p>
<p>Note how al_flip_display(3alleg5) usually already waits for the vertical retrace, so unless you are doing something special, there is no reason to call this function.</p>
<p>Returns false if not possible, true if successful.</p> <h2>SEE ALSO</h2>
<p>al_flip_display(3alleg5)</p>
