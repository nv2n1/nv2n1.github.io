---
title: "al_install_haptic(3)"
name: "al_install_haptic"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_install_haptic/"
description: "al_install_haptic – Allegro 5 API"
---

<p>al_install_haptic – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
bool al_install_haptic(void)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Installs the haptic (force feedback) device subsystem. This must be called before using any other haptic-related functions. Returns true if the haptics subsystem could be initialized correctly, false in case of error.</p>
<p>For portability you should first open a display before calling al_install_haptic(3alleg5). On some platforms, such as DirectInput under Windows, al_install_haptic(3alleg5) will only work if at least one active display is available. This display must stay available until al_uninstall_haptic(3alleg5) is called.</p>
<p>If you need to close and reopen your active display for example, then you should call al_uninstall_haptic(3alleg5) before closing the display, and al_install_haptic(3alleg5) after opening it again.</p> <h2>SINCE</h2>
<p>5.1.8</p> <p><i>[Unstable API]:</i> Perhaps could be simplified due to limited support for all the exposed features across all of the platforms. Awaiting feedback from users.</p>
