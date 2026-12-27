---
title: "unpost_menu(3)"
name: "unpost_menu"
section: "3"
letter: "u"
url: "/docs/linux/man/3-unpost_menu/"
description: "post_menu, unpost_menu – write or erase menus from associated subwindows"
---

<p><b>post_menu</b>, <b>unpost_menu</b> - write or erase menus from associated subwindows</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;menu.h&gt;
int post_menu(MENU *menu);
int unpost_menu(MENU *menu);</code></pre><h2>DESCRIPTION</h2>
<p>The function <b>post_menu</b> displays a menu to its associated subwindow. To trigger physical display of the subwindow, use <b>refresh</b>(3NCURSES) or some equivalent <b>curses</b> routine (the implicit <b>doupdate</b> triggered by an <b>curses</b> input request will do). <b>post_menu</b> resets the selection status of all items.</p>
<p>The function <b>unpost_menu</b> erases menu from its associated subwindow.</p> <h2>RETURN VALUE</h2>
<p>These routines return one of the following:</p>
<dl> 
<dt><b>E_OK</b></dt> 
<dd>The routine succeeded.</dd> 
<dt><b>E_SYSTEM_ERROR</b></dt> 
<dd>System error occurred (see <b><a href="/docs/linux/man/3-errno/">errno</a></b>(3)).</dd> 
<dt><b>E_BAD_ARGUMENT</b></dt> 
<dd>Routine detected an incorrect or out-of-range argument.</dd> 
<dt><b>E_POSTED</b></dt> 
<dd>The menu has already been posted.</dd> 
<dt><b>E_BAD_STATE</b></dt> 
<dd>Routine was called from an initialization or termination function.</dd> 
<dt><b>E_NO_ROOM</b></dt> 
<dd>Menu is too large for its window. You should consider using <b>set_menu_format</b> to solve the problem.</dd> 
<dt><b>E_NOT_POSTED</b></dt> 
<dd>The menu has not been posted.</dd> 
<dt><b>E_NOT_CONNECTED</b></dt> 
<dd>No items are connected to the menu.</dd>
</dl> <h2>PORTABILITY</h2>
<p>These routines emulate the System V menu library. They were not supported on Version 7 or BSD versions.</p> <h2>AUTHORS</h2>
<p>Juergen Pfeifer. Manual pages and adaptation for new curses by Eric S. Raymond.</p> <h2>SEE ALSO</h2>
<p><b>ncurses</b>(3NCURSES), <b>menu</b>(3MENU)</p>
