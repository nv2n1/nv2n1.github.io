---
title: "al_find_menu_item(3)"
name: "al_find_menu_item"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_find_menu_item/"
description: "al_find_menu_item – Allegro 5 API"
---

<p>al_find_menu_item – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_native_dialog.h&gt;
bool al_find_menu_item(ALLEGRO_MENU *haystack, uint16_t id, ALLEGRO_MENU **menu,
   int *index)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Searches in the haystack menu for an item with the given id. (Note that this only represents a literal ID, and cannot be used as an index.)</p>
<p>If menu and index are not NULL, they will be set as the parent menu containing the item and the zero-based (positive) index of the item. (If the menu item was not found, then their values are undefined.)</p>
<p>Returns true if the menu item was found.</p> <h2>SINCE</h2>
<p>5.1.0</p> <h2>SEE ALSO</h2>
<p>al_find_menu(3alleg5)</p>
