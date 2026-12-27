---
title: "menu_visible(3)"
name: "menu_visible"
section: "3"
letter: "m"
url: "/docs/linux/man/3-menu_visible/"
description: "item_visible – check visibility of a menu item"
---

<p><b>item_visible</b> - check visibility of a menu item</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;menu.h&gt;
bool item_visible(const ITEM *item);</code></pre><h2>DESCRIPTION</h2>
<p>A menu item is visible when it is in the portion of a posted menu that is mapped onto the screen (if the menu is scrollable, in particular, this portion will be smaller than the whole menu).</p> <h2>PORTABILITY</h2>
<p>These routines emulate the System V menu library. They were not supported on Version 7 or BSD versions.</p> <h2>AUTHORS</h2>
<p>Juergen Pfeifer. Manual pages and adaptation for new curses by Eric S. Raymond.</p> <h2>SEE ALSO</h2>
<p><b>ncurses</b>(3NCURSES), <b>menu</b>(3MENU)</p>
