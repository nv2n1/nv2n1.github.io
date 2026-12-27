---
title: "set_menu_win(3)"
name: "set_menu_win"
section: "3"
letter: "s"
url: "/docs/linux/man/3-set_menu_win/"
description: "menu_win – make and break menu window and subwindow associations"
---

<p><b>menu_win</b> - make and break menu window and subwindow associations</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;menu.h&gt;
int set_menu_win(MENU *menu, WINDOW *win);
WINDOW *menu_win(const MENU *menu);
int set_menu_sub(MENU *menu, WINDOW *sub);
WINDOW *menu_sub(const MENU *menu);
int scale_menu(const MENU *menu, int *rows, int *columns);</code></pre><h2>DESCRIPTION</h2>
<p>Every menu has an associated pair of <b>curses</b> windows. The menu window displays any title and border associated with the window; the menu subwindow displays the items of the menu that are currently available for selection.</p>
<p>The first four functions get and set those windows. It is not necessary to set either window; by default, the driver code uses <b>stdscr</b> for both.</p>
<p>In the <b>set_</b> functions, window argument of <i>NULL</i> is treated as though it were <b>stsdcr</b>. A menu argument of <i>NULL</i> is treated as a request to change the system default menu window or subwindow.</p>
<p>The function <b>scale_menu</b> returns the minimum size required for the subwindow of <i>menu</i>.</p> <h2>RETURN VALUE</h2>
<p>Routines that return pointers return <i>NULL</i> on error. Routines that return an integer return one of the following error codes:</p>
<dl> 
<dt><b>E_OK</b></dt> 
<dd>The routine succeeded.</dd> 
<dt><b>E_SYSTEM_ERROR</b></dt> 
<dd>System error occurred (see <b><a href="/docs/linux/man/3-errno/">errno</a></b>(3)).</dd> 
<dt><b>E_BAD_ARGUMENT</b></dt> 
<dd>Routine detected an incorrect or out-of-range argument.</dd> 
<dt><b>E_POSTED</b></dt> 
<dd>The menu has already been posted.</dd> 
<dt><b>E_NOT_CONNECTED</b></dt> 
<dd>No items are connected to the menu.</dd>
</dl> <h2>PORTABILITY</h2>
<p>These routines emulate the System V menu library. They were not supported on Version 7 or BSD versions.</p> <h2>AUTHORS</h2>
<p>Juergen Pfeifer. Manual pages and adaptation for new curses by Eric S. Raymond.</p> <h2>SEE ALSO</h2>
<p><b>ncurses</b>(3NCURSES), <b>curses_variables</b>(3NCURSES), <b>menu</b>(3MENU)</p>
