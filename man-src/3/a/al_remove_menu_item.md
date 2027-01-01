---
title: "al_remove_menu_item(3)"
name: "al_remove_menu_item"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_remove_menu_item/"
description: "al_remove_menu_item – Allegro 5 API"
---

<p>al_remove_menu_item – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_native_dialog.h&gt;
bool al_remove_menu_item(ALLEGRO_MENU *menu, int pos)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Removes the specified item from the menu and destroys it. If the item contains a sub-menu, it too is destroyed. Any references to it are invalidated. If you want to preserve that sub-menu, you should first make a copy with al_clone_menu(3alleg5).</p>
<p>This is safe to call on a menu that is currently being displayed.</p>
<p>Returns true if an item was removed.</p> <h2>SINCE</h2>
<p>5.1.0</p> <h2>SEE ALSO</h2>
<p>al_append_menu_item(3alleg5), al_insert_menu_item(3alleg5), al_destroy_menu(3alleg5)</p>
