---
title: "al_find_menu(3)"
name: "al_find_menu"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_find_menu/"
description: "al_find_menu – Allegro 5 API"
---

<p>al_find_menu – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_native_dialog.h&gt;
ALLEGRO_MENU *al_find_menu(ALLEGRO_MENU *haystack, uint16_t id)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Searches in the haystack menu for any submenu with the given id. (Note that this only represents a literal ID, and cannot be used as an index.)</p>
<p>Returns the menu, if found. Otherwise returns NULL.</p> <h2>SINCE</h2>
<p>5.1.0</p> <h2>SEE ALSO</h2>
<p>al_find_menu_item(3alleg5)</p>
