---
title: "al_insert_menu_item(3)"
name: "al_insert_menu_item"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_insert_menu_item/"
description: "al_insert_menu_item – Allegro 5 API"
---

<p>al_insert_menu_item – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_native_dialog.h&gt;
int al_insert_menu_item(ALLEGRO_MENU *parent, int pos, char const *title,
   uint16_t id, int flags, ALLEGRO_BITMAP *icon, ALLEGRO_MENU *submenu)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Inserts a menu item at the spot specified. See the introductory text for a detailed explanation of how the pos parameter is interpreted.</p>
<p>The parent menu can be a popup menu or a regular menu. To underline one character in the title, prefix it with an ampersand.</p>
<p>The flags can be any combination of:</p>
<dl> 
<dt>ALLEGRO_MENU_ITEM_DISABLED</dt> 
<dd>The item is “grayed out” and cannot be selected.</dd> 
<dt>ALLEGRO_MENU_ITEM_CHECKBOX</dt> 
<dd>The item is a check box. This flag can only be set at the time the menu is created. If a check box is clicked, it will automatically be toggled.</dd> 
<dt>ALLEGRO_MENU_ITEM_CHECKED</dt> 
<dd>The item is checked. If set, ALLEGRO_MENU_ITEM_CHECKBOX will automatically be set as well.</dd>
</dl>
<p>The icon is not yet supported.</p>
<p>The submenu parameter indicates that this item contains a child menu. The child menu must have previously been created with al_create_menu, and not be associated with any other menu.</p>
<p>Returns the index at which the item was inserted (which can be different than what is implied by pos), or -1 if there was an error.</p> <h2>SINCE</h2>
<p>5.1.0</p> <h2>SEE ALSO</h2>
<p>al_append_menu_item(3alleg5), al_remove_menu_item(3alleg5)</p>
