---
title: "al_build_menu(3)"
name: "al_build_menu"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_build_menu/"
description: "al_build_menu – Allegro 5 API"
---

<p>al_build_menu – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_native_dialog.h&gt;
ALLEGRO_MENU *al_build_menu(ALLEGRO_MENU_INFO *info)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Builds a menu based on the specifications of a sequence of ALLEGRO_MENU_INFO elements.</p>
<p>Returns a pointer to the root ALLEGRO_MENU, or NULL on failure. To gain access to the other menus and items, you will need to search for them using al_find_menu_item(3alleg5).</p> <h2>SINCE</h2>
<p>5.1.0</p> <h2>SEE ALSO</h2>
<p>ALLEGRO_MENU_INFO(3alleg5), al_create_menu(3alleg5), al_create_popup_menu(3alleg5)</p>
