---
title: "al_destroy_menu(3)"
name: "al_destroy_menu"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_destroy_menu/"
description: "al_destroy_menu – Allegro 5 API"
---

<p>al_destroy_menu – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_native_dialog.h&gt;
void al_destroy_menu(ALLEGRO_MENU *menu)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Destroys an entire menu, including its sub-menus. Any references to it or a sub-menu are no longer valid. It is safe to call this on a menu that is currently being displayed.</p> <h2>SINCE</h2>
<p>5.1.0</p> <h2>SEE ALSO</h2>
<p>al_remove_menu_item(3alleg5)</p>
