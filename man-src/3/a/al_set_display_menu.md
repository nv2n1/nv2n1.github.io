---
title: "al_set_display_menu(3)"
name: "al_set_display_menu"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_set_display_menu/"
description: "al_set_display_menu – Allegro 5 API"
---

<p>al_set_display_menu – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_native_dialog.h&gt;
bool al_set_display_menu(ALLEGRO_DISPLAY *display, ALLEGRO_MENU *menu)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Associates the menu with the display and shows it. If there was a previous menu associated with the display, it will be destroyed. If you don’t want that to happen, you should first remove the menu with al_remove_display_menu(3alleg5).</p>
<p>If the menu is already attached to a display, it will not be attached to the new display. If menu is NULL, the current menu will still be destroyed.</p> <p><i>Note:</i> Attaching a menu may cause the window as available to your application to be resized! You should listen for a resize event, check how much space was lost, and resize the window accordingly if you want to maintain your window’s prior size.</p> <p>Returns true if successful.</p> <h2>SINCE</h2>
<p>5.1.0</p> <h2>SEE ALSO</h2>
<p>al_create_menu(3alleg5), al_remove_display_menu(3alleg5)</p>
