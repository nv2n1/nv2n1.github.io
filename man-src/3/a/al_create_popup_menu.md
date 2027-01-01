---
title: "al_create_popup_menu(3)"
name: "al_create_popup_menu"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_create_popup_menu/"
description: "al_create_popup_menu – Allegro 5 API"
---

<p>al_create_popup_menu – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_native_dialog.h&gt;
ALLEGRO_MENU *al_create_popup_menu(void)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Creates a menu container for popup menus. Only the root (outermost) menu should be created with this function. Sub menus of popups should be created with al_create_menu(3alleg5).</p>
<p>Returns NULL on failure.</p> <h2>SINCE</h2>
<p>5.1.0</p> <h2>SEE ALSO</h2>
<p>al_create_menu(3alleg5), al_build_menu(3alleg5)</p>
