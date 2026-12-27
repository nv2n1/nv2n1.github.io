---
title: "free_menu(3)"
name: "free_menu"
section: "3"
letter: "f"
url: "/docs/linux/man/3-free_menu/"
description: "new_menu, free_menu – create and destroy menus"
---

<p><b>new_menu</b>, <b>free_menu</b> - create and destroy menus</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;menu.h&gt;
MENU *new_menu(ITEM **items);
int free_menu(MENU *menu);</code></pre><h2>DESCRIPTION</h2>
<p>The function <b>new_menu</b> creates a new menu connected to a specified item pointer array (which must be <i>NULL</i>-terminated).</p>
<p>The function <b>free_menu</b> disconnects <i>menu</i> from its item array and frees the storage allocated for the menu.</p> <h2>RETURN VALUE</h2>
<p>The function <b>new_menu</b> returns <i>NULL</i> on error. It sets <b>errno</b> according to the function's failure:</p>
<dl> 
<dt><b>E_NOT_CONNECTED</b></dt> 
<dd>No items are connected to the menu.</dd> 
<dt><b>E_SYSTEM_ERROR</b></dt> 
<dd>System error occurred, e.g., malloc failure.</dd>
</dl>
<p>The function <b>free_menu</b> returns one of the following:</p>
<dl> 
<dt><b>E_OK</b></dt> 
<dd>The routine succeeded.</dd> 
<dt><b>E_SYSTEM_ERROR</b></dt> 
<dd>System error occurred (see <b><a href="/docs/linux/man/3-errno/">errno</a></b>(3)).</dd> 
<dt><b>E_BAD_ARGUMENT</b></dt> 
<dd>Routine detected an incorrect or out-of-range argument.</dd> 
<dt><b>E_POSTED</b></dt> 
<dd>The menu has already been posted.</dd>
</dl> <h2>PORTABILITY</h2>
<p>These routines emulate the System V menu library. They were not supported on Version 7 or BSD versions.</p> <h2>AUTHORS</h2>
<p>Juergen Pfeifer. Manual pages and adaptation for new curses by Eric S. Raymond.</p> <h2>SEE ALSO</h2>
<p><b>ncurses</b>(3NCURSES), <b>menu</b>(3MENU)</p>
