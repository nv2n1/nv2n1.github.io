---
title: "al_get_menu_item_icon(3)"
name: "al_get_menu_item_icon"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_get_menu_item_icon/"
description: "al_get_menu_item_icon – Allegro 5 API"
---

<p>al_get_menu_item_icon – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_native_dialog.h&gt;
ALLEGRO_BITMAP *al_get_menu_item_icon(ALLEGRO_MENU *menu, int pos)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Returns the icon associated with the menu. It is safe to draw to the returned bitmap, but you must call al_set_menu_item_icon(3alleg5) in order for the changes to be applied.</p>
<p>Returns NULL if the item was not found or if it has no icon.</p> <h2>SINCE</h2>
<p>5.1.0</p> <h2>SEE ALSO</h2>
<p>al_set_menu_item_icon(3alleg5)</p>
