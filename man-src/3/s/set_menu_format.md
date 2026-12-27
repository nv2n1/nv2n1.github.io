---
title: "set_menu_format(3)"
name: "set_menu_format"
section: "3"
letter: "s"
url: "/docs/linux/man/3-set_menu_format/"
description: "set_menu_format, menu_format – set and get menu sizes"
---

<p><b>set_menu_format</b>, <b>menu_format</b> - set and get menu sizes</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;menu.h&gt;
int set_menu_format(MENU *menu, int rows, int cols);
void menu_format(const MENU *menu, int *rows, int *cols);</code></pre><h2>DESCRIPTION</h2>
<p>The function <b>set_menu_format</b> sets the maximum display size of the given menu. If this size is too small to display all menu items, the menu will be made scrollable. If this size is larger than the menus subwindow and the subwindow is too small to display all menu items, <b>post_menu</b> will fail.</p>
<p>The default format is 16 rows, 1 column. Calling <b>set_menu_format</b> with a null menu pointer will change this default. A zero row or column argument to <b>set_menu_format</b> is interpreted as a request not to change the current value.</p>
<p>The function <b>menu_format</b> returns the maximum-size constraints for the given menu into the storage addressed by <b>rows</b> and <b>cols</b>.</p> <h2>RETURN VALUE</h2>
<p>These routines returns one of the following:</p>
<dl> 
<dt><b>E_OK</b></dt> 
<dd>The routine succeeded.</dd> 
<dt><b>E_SYSTEM_ERROR</b></dt> 
<dd>System error occurred (see <b><a href="/docs/linux/man/3-errno/">errno</a></b>(3)).</dd> 
<dt><b>E_BAD_ARGUMENT</b></dt> 
<dd>Routine detected an incorrect or out-of-range argument.</dd> 
<dt><b>E_POSTED</b></dt> 
<dd>The menu is already posted.</dd> 
<dt><b>E_NOT_CONNECTED</b></dt> 
<dd>No items are connected to the menu.</dd>
</dl> <h2>PORTABILITY</h2>
<p>These routines emulate the System V menu library. They were not supported on Version 7 or BSD versions.</p> <h2>AUTHORS</h2>
<p>Juergen Pfeifer. Manual pages and adaptation for new curses by Eric S. Raymond.</p> <h2>SEE ALSO</h2>
<p><b>ncurses</b>(3NCURSES), <b>menu</b>(3MENU)</p>
