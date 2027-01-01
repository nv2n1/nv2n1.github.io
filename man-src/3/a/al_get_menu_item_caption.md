---
title: "al_get_menu_item_caption(3)"
name: "al_get_menu_item_caption"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_get_menu_item_caption/"
description: "al_get_menu_item_caption – Allegro 5 API"
---

<p>al_get_menu_item_caption – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_native_dialog.h&gt;
const char *al_get_menu_item_caption(ALLEGRO_MENU *menu, int pos)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Returns the caption associated with the menu item. It is valid as long as the caption is not modified.</p>
<p>Returns NULL if the item was not found.</p> <h2>SINCE</h2>
<p>5.1.0</p> <h2>SEE ALSO</h2>
<p>al_set_menu_item_caption(3alleg5)</p>
