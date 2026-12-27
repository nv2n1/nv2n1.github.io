---
title: "set_item_userptr(3)"
name: "set_item_userptr"
section: "3"
letter: "s"
url: "/docs/linux/man/3-set_item_userptr/"
description: "set_item_userptr, item_userptr – associate application data with a menu item"
---

<p><b>set_item_userptr</b>, <b>item_userptr</b> - associate application data with a menu item</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;menu.h&gt;
int set_item_userptr(ITEM *item, void *userptr);
void *item_userptr(const ITEM *item);</code></pre><h2>DESCRIPTION</h2>
<p>Every menu item has a field that can be used to hold application-specific data (that is, the menu-driver code leaves it alone). These functions get and set that field.</p> <h2>RETURN VALUE</h2>
<p>The function <b>item_userptr</b> returns a pointer (possibly <i>NULL</i>). It does not set <b>errno</b>.</p>
<p>The <b>set_item_userptr</b> always returns <b>E_OK</b> (success).</p> <h2>PORTABILITY</h2>
<p>These routines emulate the System V menu library. They were not supported on Version 7 or BSD versions.</p>
<p>The user pointer is a void pointer. We chose not to leave it as a char pointer for SVr4 compatibility.</p> <h2>AUTHORS</h2>
<p>Juergen Pfeifer. Manual pages and adaptation for new curses by Eric S. Raymond.</p> <h2>SEE ALSO</h2>
<p><b>ncurses</b>(3NCURSES), <b>menu</b>(3MENU)</p>
