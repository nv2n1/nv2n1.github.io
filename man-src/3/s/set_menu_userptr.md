---
title: "set_menu_userptr(3)"
name: "set_menu_userptr"
section: "3"
letter: "s"
url: "/docs/linux/man/3-set_menu_userptr/"
description: "set_menu_userptr, menu_userptr – associate application data with a menu item"
---

<p><b>set_menu_userptr</b>, <b>menu_userptr</b> - associate application data with a menu item</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;menu.h&gt;
int set_menu_userptr(MENU *menu, void *userptr);
void *menu_userptr(const MENU *menu);</code></pre><h2>DESCRIPTION</h2>
<p>Every menu and every menu item has a field that can be used to hold application-specific data (that is, the menu-driver code leaves it alone). These functions get and set the menu user pointer field.</p> <h2>RETURN VALUE</h2>
<p><b>menu_userptr</b> returns a pointer (which may be <i>NULL</i>). It does not set <b>errno</b>.</p>
<p><b>set_menu_userptr</b> returns <b>E_OK</b> (success).</p> <h2>PORTABILITY</h2>
<p>These routines emulate the System V menu library. They were not supported on Version 7 or BSD versions.</p>
<p>The user pointer is a void pointer. We chose not to leave it as a char pointer for SVr4 compatibility.</p> <h2>AUTHORS</h2>
<p>Juergen Pfeifer. Manual pages and adaptation for new curses by Eric S. Raymond.</p> <h2>SEE ALSO</h2>
<p><b>ncurses</b>(3NCURSES), <b>menu</b>(3MENU)</p>
