---
title: "al_enable_menu_event_source(3)"
name: "al_enable_menu_event_source"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_enable_menu_event_source/"
description: "al_enable_menu_event_source – Allegro 5 API"
---

<p>al_enable_menu_event_source – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_native_dialog.h&gt;
ALLEGRO_EVENT_SOURCE *al_enable_menu_event_source(ALLEGRO_MENU *menu)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Enables a unique event source for this menu. It and all of its sub-menus will use this event source. (It is safe to call this multiple times on the same menu.)</p>
<p>Returns the event source.</p> <h2>SINCE</h2>
<p>5.1.0</p> <h2>SEE ALSO</h2>
<p>al_register_event_source(3alleg5), al_get_default_menu_event_source(3alleg5), al_disable_menu_event_source(3alleg5)</p>
