---
title: "al_remove_display_menu(3)"
name: "al_remove_display_menu"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_remove_display_menu/"
description: "al_remove_display_menu – Allegro 5 API"
---

<p>al_remove_display_menu – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_native_dialog.h&gt;
ALLEGRO_MENU *al_remove_display_menu(ALLEGRO_DISPLAY *display)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Detaches the menu associated with the display and returns it. The menu can then be used on a different display.</p>
<p>If you simply want to destroy the active menu, you can call al_set_display_menu(3alleg5) with a NULL menu.</p> <h2>SINCE</h2>
<p>5.1.0</p> <h2>SEE ALSO</h2>
<p>al_set_display_menu(3alleg5)</p>
