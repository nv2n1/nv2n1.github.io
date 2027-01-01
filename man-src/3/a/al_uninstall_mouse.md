---
title: "al_uninstall_mouse(3)"
name: "al_uninstall_mouse"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_uninstall_mouse/"
description: "al_uninstall_mouse – Allegro 5 API"
---

<p>al_uninstall_mouse – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
void al_uninstall_mouse(void)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Uninstalls the active mouse driver, if any. This will automatically unregister the mouse event source with any event queues.</p>
<p>This function is automatically called when Allegro is shut down.</p>
