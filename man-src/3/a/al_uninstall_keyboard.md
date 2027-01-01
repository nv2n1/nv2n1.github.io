---
title: "al_uninstall_keyboard(3)"
name: "al_uninstall_keyboard"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_uninstall_keyboard/"
description: "al_uninstall_keyboard – Allegro 5 API"
---

<p>al_uninstall_keyboard – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
void al_uninstall_keyboard(void)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Uninstalls the active keyboard driver, if any. This will automatically unregister the keyboard event source with any event queues.</p>
<p>This function is automatically called when Allegro is shut down.</p> <h2>SEE ALSO</h2>
<p>al_install_keyboard(3alleg5)</p>
