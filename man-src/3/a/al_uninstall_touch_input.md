---
title: "al_uninstall_touch_input(3)"
name: "al_uninstall_touch_input"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_uninstall_touch_input/"
description: "al_uninstall_touch_input – Allegro 5 API"
---

<p>al_uninstall_touch_input – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
void al_uninstall_touch_input(void)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Uninstalls the active touch input driver. If no touch input driver was active, this function does nothing.</p>
<p>This function is automatically called when Allegro is shut down.</p> <h2>SINCE</h2>
<p>5.1.0</p> <h2>SEE ALSO</h2>
<p>al_install_touch_input(3alleg5)</p>
