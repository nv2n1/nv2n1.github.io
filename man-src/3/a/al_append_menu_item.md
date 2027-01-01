---
title: "al_append_menu_item(3)"
name: "al_append_menu_item"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_append_menu_item/"
description: "al_append_menu_item – Allegro 5 API"
---

<p>al_append_menu_item – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_native_dialog.h&gt;
int al_append_menu_item(ALLEGRO_MENU *parent, char const *title, uint16_t id,
   int flags, ALLEGRO_BITMAP *icon, ALLEGRO_MENU *submenu)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Appends a menu item to the end of the menu. See al_insert_menu_item(3alleg5) for more information.</p> <h2>SINCE</h2>
<p>5.1.0</p> <h2>SEE ALSO</h2>
<p>al_insert_menu_item(3alleg5), al_remove_menu_item(3alleg5)</p>
