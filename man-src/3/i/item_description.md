---
title: "item_description(3)"
name: "item_description"
section: "3"
letter: "i"
url: "/docs/linux/man/3-item_description/"
description: "item_name, item_description – get menu item name and description fields"
---

<p><b>item_name</b>, <b>item_description</b> - get menu item name and description fields</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;menu.h&gt;
const char *item_name(const ITEM *item);
const char *item_description(const ITEM *item);</code></pre><h2>DESCRIPTION</h2>
<p>The function <b>item_name</b> returns the name part of the given item. <br/> The function <b>item_description</b> returns the description part of the given item.</p> <h2>RETURN VALUE</h2>
<p>These routines return a pointer (which may be <i>NULL</i>). They do not set <b>errno</b>.</p> <h2>PORTABILITY</h2>
<p>These routines emulate the System V menu library. They were not supported on Version 7 or BSD versions.</p> <h2>AUTHORS</h2>
<p>Juergen Pfeifer. Manual pages and adaptation for new curses by Eric S. Raymond.</p> <h2>SEE ALSO</h2>
<p><b>ncurses</b>(3NCURSES), <b>menu</b>(3MENU)</p>
