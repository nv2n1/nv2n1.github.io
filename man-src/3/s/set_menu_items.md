---
title: "set_menu_items(3)"
name: "set_menu_items"
section: "3"
letter: "s"
url: "/docs/linux/man/3-set_menu_items/"
description: "set_menu_items, menu_items, item_count – make and break connections between items and menus"
---

<p><b>set_menu_items</b>, <b>menu_items</b>, <b>item_count</b> - make and break connections between items and menus</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;menu.h&gt;
int set_menu_items(MENU *menu, ITEM **items);
ITEM **menu_items(const MENU *menu);
int item_count(const MENU *menu);</code></pre><h2>DESCRIPTION</h2>
<p>The function <b>set_menu_items</b> changes the item pointer array of the given <i>menu</i>. The array must be terminated by a <i>NULL</i>.</p>
<p>The function <b>menu_items</b> returns the item array of the given menu.</p>
<p>The function <b>item_count</b> returns the count of items in <i>menu</i>.</p> <h2>RETURN VALUE</h2>
<p>The function <b>menu_items</b> returns a pointer (which may be <i>NULL</i>). It does not set <b>errno</b>.</p>
<p>The function <b>item_count</b> returns <b>ERR</b> (the general <b>curses</b> error return value) if its <i>menu</i> parameter is <i>NULL .</i></p>
<p>The function <b>set_menu_items</b> returns one of the following codes on error:</p>
<dl> 
<dt><b>E_OK</b></dt> 
<dd>The routine succeeded.</dd> 
<dt><b>E_BAD_ARGUMENT</b></dt> 
<dd>Routine detected an incorrect or out-of-range argument.</dd> 
<dt><b>E_NOT_CONNECTED</b></dt> 
<dd>No items are connected to the menu.</dd> 
<dt><b>E_POSTED</b></dt> 
<dd>The menu is already posted.</dd> 
<dt><b>E_SYSTEM_ERROR</b></dt> 
<dd>System error occurred (see <b><a href="/docs/linux/man/3-errno/">errno</a></b>(3)).</dd>
</dl> <h2>PORTABILITY</h2>
<p>These routines emulate the System V menu library. They were not supported on Version 7 or BSD versions.</p>
<p>The SVr4 menu library documentation specifies the <b>item_count</b> error value as -1 (which is the value of <b>ERR</b>).</p> <h2>AUTHORS</h2>
<p>Juergen Pfeifer. Manual pages and adaptation for new curses by Eric S. Raymond.</p> <h2>SEE ALSO</h2>
<p><b>ncurses</b>(3NCURSES), <b>menu</b>(3MENU)</p>
