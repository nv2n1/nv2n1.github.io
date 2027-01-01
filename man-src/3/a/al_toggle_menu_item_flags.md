---
title: "al_toggle_menu_item_flags(3)"
name: "al_toggle_menu_item_flags"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_toggle_menu_item_flags/"
description: "al_toggle_menu_item_flags – Allegro 5 API"
---

<p>al_toggle_menu_item_flags – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_native_dialog.h&gt;
int al_toggle_menu_item_flags(ALLEGRO_MENU *menu, int pos, int flags)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Toggles the specified menu item’s flags. See al_insert_menu_item(3alleg5) for a description of the available flags.</p>
<p>Returns a bitfield of only the specified flags that are set after the toggle. A flag that was not toggled will not be returned, even if it is set. Returns -1 if the id is invalid.</p> <h2>SINCE</h2>
<p>5.1.0</p> <p><i>[Unstable API]:</i> Redundant with al_get/set_menu_item_flags.</p> <h2>SEE ALSO</h2>
<p>al_get_menu_item_flags(3alleg5), al_set_menu_item_flags(3alleg5)</p>
