---
title: "al_install_keyboard(3)"
name: "al_install_keyboard"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_install_keyboard/"
description: "al_install_keyboard – Allegro 5 API"
---

<p>al_install_keyboard – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
bool al_install_keyboard(void)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Install a keyboard driver. Returns true if successful. If a driver was already installed, nothing happens and true is returned.</p> <h2>SEE ALSO</h2>
<p>al_uninstall_keyboard(3alleg5), al_is_keyboard_installed(3alleg5)</p>
