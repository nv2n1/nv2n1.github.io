---
title: "set_item_value(3)"
name: "set_item_value"
section: "3"
letter: "s"
url: "/docs/linux/man/3-set_item_value/"
description: "set_item_value, item_value – set and get menu item values"
---

<p><b>set_item_value</b>, <b>item_value</b> - set and get menu item values</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;menu.h&gt;
int set_item_value(ITEM *item, bool value);
bool item_value(const ITEM *item);</code></pre><h2>DESCRIPTION</h2>
<p>If you turn off the menu option <b>O_ONEVALUE</b> (e.g., with <b>set_menu_opts</b> or <b>menu_opts_off</b>; see <b>opts</b>(3MENU)), the menu becomes multi-valued; that is, more than one item may simultaneously be selected.</p>
<p>In a multi_valued menu, you can used <b>set_item_value</b> to select the given menu item (second argument <b>TRUE</b>) or deselect it (second argument <b>FALSE</b>).</p> <h2>RETURN VALUE</h2>
<p>The function <b>set_item_value</b> returns one of the following:</p>
<dl> 
<dt><b>E_OK</b></dt> 
<dd>The routine succeeded.</dd> 
<dt><b>E_SYSTEM_ERROR</b></dt> 
<dd>System error occurred (see <b><a href="/docs/linux/man/3-errno/">errno</a></b>(3)).</dd> 
<dt><b>E_REQUEST_DENIED</b></dt> 
<dd>The menu driver could not process the request.</dd>
</dl> <h2>PORTABILITY</h2>
<p>These routines emulate the System V menu library. They were not supported on Version 7 or BSD versions.</p> <h2>AUTHORS</h2>
<p>Juergen Pfeifer. Manual pages and adaptation for new curses by Eric S. Raymond.</p> <h2>SEE ALSO</h2>
<p><b>ncurses</b>(3NCURSES), <b>menu</b>(3MENU)</p>
