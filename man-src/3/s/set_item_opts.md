---
title: "set_item_opts(3)"
name: "set_item_opts"
section: "3"
letter: "s"
url: "/docs/linux/man/3-set_item_opts/"
description: "set_item_opts, item_opts_on, item_opts_off, item_opts – set and get menu item options"
---

<p><b>set_item_opts</b>, <b>item_opts_on</b>, <b>item_opts_off</b>, <b>item_opts</b> - set and get menu item options</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;menu.h&gt;
int set_item_opts(ITEM *item, Item_Options opts);
Item_Options item_opts(const ITEM *item);
int item_opts_on(ITEM *item, Item_Options opts);
int item_opts_off(ITEM *item, Item_Options opts);</code></pre><h2>DESCRIPTION</h2>
<p>The function <b>set_item_opts</b> sets all the given item's option bits (menu option bits may be logically “or”-ed together).</p>
<p>The function <b>item_opts_on</b> turns on the given option bits, and leaves others alone.</p>
<p>The function <b>item_opts_off</b> turns off the given option bits, and leaves others alone.</p>
<p>The function <b>item_opts</b> returns the item's current option bits.</p>
<p>There is only one defined option bit mask, <b>O_SELECTABLE</b>. When this is on, the item may be selected during menu processing. This option defaults to on.</p> <h2>RETURN VALUE</h2>
<p>Except for <b>item_opts</b>, each routine returns one of the following:</p>
<dl> 
<dt><b>E_OK</b></dt> 
<dd>The routine succeeded.</dd> 
<dt><b>E_SYSTEM_ERROR</b></dt> 
<dd>System error occurred (see <b><a href="/docs/linux/man/3-errno/">errno</a></b>(3)).</dd>
</dl> <h2>PORTABILITY</h2>
<p>These routines emulate the System V menu library. They were not supported on Version 7 or BSD versions.</p> <h2>AUTHORS</h2>
<p>Juergen Pfeifer. Manual pages and adaptation for new curses by Eric S. Raymond.</p> <h2>SEE ALSO</h2>
<p><b>ncurses</b>(3NCURSES), <b>menu</b>(3MENU)</p>
