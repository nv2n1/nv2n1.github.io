---
title: "pos_menu_cursor(3)"
name: "pos_menu_cursor"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pos_menu_cursor/"
description: "pos_menu_cursor – position a menu's cursor"
---

<p><b>pos_menu_cursor</b> - position a menu's cursor</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;menu.h&gt;
int pos_menu_cursor(const MENU *menu);</code></pre><h2>DESCRIPTION</h2>
<p>The function <b>pos_menu_cursor</b> restores the cursor to the current position associated with the menu's selected item. This is useful after <b>curses</b> routines have been called to do screen-painting in response to a menu select.</p> <h2>RETURN VALUE</h2>
<p>This routine returns one of the following:</p>
<dl> 
<dt><b>E_OK</b></dt> 
<dd>The routine succeeded.</dd> 
<dt><b>E_SYSTEM_ERROR</b></dt> 
<dd>System error occurred (see <b><a href="/docs/linux/man/3-errno/">errno</a></b>(3)).</dd> 
<dt><b>E_BAD_ARGUMENT</b></dt> 
<dd>Routine detected an incorrect or out-of-range argument.</dd> 
<dt><b>E_NOT_POSTED</b></dt> 
<dd>The menu has not been posted.</dd>
</dl> <h2>PORTABILITY</h2>
<p>These routines emulate the System V menu library. They were not supported on Version 7 or BSD versions.</p> <h2>AUTHORS</h2>
<p>Juergen Pfeifer. Manual pages and adaptation for new curses by Eric S. Raymond.</p> <h2>SEE ALSO</h2>
<p><b>ncurses</b>(3NCURSES), <b>menu</b>(3MENU)</p>
