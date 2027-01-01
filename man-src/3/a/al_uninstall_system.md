---
title: "al_uninstall_system(3)"
name: "al_uninstall_system"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_uninstall_system/"
description: "al_uninstall_system – Allegro 5 API"
---

<p>al_uninstall_system – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
void al_uninstall_system(void)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Closes down the Allegro system.</p> <p>Note: al_uninstall_system() can be called without a corresponding al_install_system(3alleg5) call, e.g. from atexit().</p>
