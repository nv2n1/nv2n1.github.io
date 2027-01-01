---
title: "al_get_menu_item_flags(3)"
name: "al_get_menu_item_flags"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_get_menu_item_flags/"
description: "al_get_menu_item_flags – Allegro 5 API"
---

<p>al_get_menu_item_flags – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_native_dialog.h&gt;
int al_get_menu_item_flags(ALLEGRO_MENU *menu, int pos)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Returns the currently set flags. See al_insert_menu_item(3alleg5) for a description of the available flags.</p>
<p>Returns -1 if the item was not found.</p> <h2>SINCE</h2>
<p>5.1.0</p> <h2>SEE ALSO</h2>
<p>al_set_menu_item_flags(3alleg5), al_toggle_menu_item_flags(3alleg5)</p>
