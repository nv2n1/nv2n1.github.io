---
title: "al_set_menu_item_caption(3)"
name: "al_set_menu_item_caption"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_set_menu_item_caption/"
description: "al_set_menu_item_caption – Allegro 5 API"
---

<p>al_set_menu_item_caption – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_native_dialog.h&gt;
void al_set_menu_item_caption(ALLEGRO_MENU *menu, int pos, const char *caption)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Updates the menu item caption with the new caption. This will invalidate any previous calls to al_get_menu_item_caption(3alleg5).</p> <h2>SINCE</h2>
<p>5.1.0</p> <h2>SEE ALSO</h2>
<p>al_get_menu_item_caption(3alleg5)</p>
