---
title: "al_install_mouse(3)"
name: "al_install_mouse"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_install_mouse/"
description: "al_install_mouse – Allegro 5 API"
---

<p>al_install_mouse – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
bool al_install_mouse(void)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Install a mouse driver.</p>
<p>Returns true if successful. If a driver was already installed, nothing happens and true is returned.</p>
