---
title: "al_set_menu_item_icon(3)"
name: "al_set_menu_item_icon"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_set_menu_item_icon/"
description: "al_set_menu_item_icon – Allegro 5 API"
---

<p>al_set_menu_item_icon – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_native_dialog.h&gt;
void al_set_menu_item_icon(ALLEGRO_MENU *menu, int pos, ALLEGRO_BITMAP *icon)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Sets the icon for the specified menu item. The menu assumes ownership of the ALLEGRO_BITMAP and may invalidate the pointer, so you must clone it if you wish to continue using it.</p>
<p>If a video bitmap is passed, it will automatically be converted to a memory bitmap, so it is preferable to pass a memory bitmap.</p> <h2>SINCE</h2>
<p>5.1.0</p> <h2>SEE ALSO</h2>
<p>al_get_menu_item_icon(3alleg5), al_clone_bitmap(3alleg5)</p>
