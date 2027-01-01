---
title: "al_uninstall_haptic(3)"
name: "al_uninstall_haptic"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_uninstall_haptic/"
description: "al_uninstall_haptic – Allegro 5 API"
---

<p>al_uninstall_haptic – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
void al_uninstall_haptic(void)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Uninstalls the haptic device subsystem. This is useful since on some platforms haptic effects are bound to the active display.</p>
<p>If you need to close and reopen your active display for example, then you should call al_uninstall_haptic(3alleg5) before closing the display, and al_install_haptic(3alleg5) after opening it again.</p> <h2>SINCE</h2>
<p>5.1.8</p> <p><i>[Unstable API]:</i> Perhaps could be simplified due to limited support for all the exposed features across all of the platforms. Awaiting feedback from users.</p>
