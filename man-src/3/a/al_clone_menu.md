---
title: "al_clone_menu(3)"
name: "al_clone_menu"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_clone_menu/"
description: "al_clone_menu – Allegro 5 API"
---

<p>al_clone_menu – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_native_dialog.h&gt;
ALLEGRO_MENU *al_clone_menu(ALLEGRO_MENU *menu)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Makes a copy of a menu so that it can be reused on another display. The menu being cloned can be anything: a regular menu, a popup menu, or a sub-menu.</p>
<p>Returns the cloned menu.</p> <h2>SINCE</h2>
<p>5.1.0</p> <h2>SEE ALSO</h2>
<p>al_clone_menu_for_popup(3alleg5)</p>
