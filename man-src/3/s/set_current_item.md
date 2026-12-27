---
title: "set_current_item(3)"
name: "set_current_item"
section: "3"
letter: "s"
url: "/docs/linux/man/3-set_current_item/"
description: "mitem_current – set and get current_menu_item"
---

<p><b>mitem_current</b> - set and get current_menu_item</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;menu.h&gt;
int set_current_item(MENU *menu, ITEM *item);
ITEM *current_item(const MENU *menu);
int set_top_row(MENU *menu, int row);
int top_row(const MENU *menu);
int item_index(const ITEM *item);</code></pre><h2>DESCRIPTION</h2>
<p>The function <b>set_current_item</b> sets the current item (the item on which the menu cursor is positioned). <b>current_item</b> returns a pointer to the current item in the given menu.</p>
<p>The function <b>set_top_row</b> sets the top row of the menu to show the given row (the top row is initially 0, and is reset to this value whenever the <b>O_ROWMAJOR</b> option is toggled). The item leftmost on the given row becomes current. The function <b>top_row</b> returns the number of the top menu row being displayed.</p>
<p>The function <b>item_index</b> returns the (zero-origin) index of <i>item</i> in the menu's item pointer list.</p> <h2>RETURN VALUE</h2>
<p><b>current_item</b> returns a pointer (which may be <i>NULL</i>). It does not set <b>errno</b>.</p>
<p><b>top_row</b> and <b>item_index</b> return <b>ERR</b> (the general <b>curses</b> error value) if their <i>menu</i> parameter is <i>NULL</i>.</p>
<p><b>set_current_item</b> and <b>set_top_row</b> return one of the following:</p>
<dl> 
<dt><b>E_OK</b></dt> 
<dd>The routine succeeded.</dd> 
<dt><b>E_BAD_ARGUMENT</b></dt> 
<dd>Routine detected an incorrect or out-of-range argument.</dd> 
<dt><b>E_BAD_STATE</b></dt> 
<dd>Routine was called from an initialization or termination function.</dd> 
<dt><b>E_NOT_CONNECTED</b></dt> 
<dd>No items are connected to the menu.</dd> 
<dt><b>E_SYSTEM_ERROR</b></dt> 
<dd>System error occurred (see <b><a href="/docs/linux/man/3-errno/">errno</a></b>(3)).</dd>
</dl> <h2>PORTABILITY</h2>
<p>These routines emulate the System V menu library. They were not supported on Version 7 or BSD versions.</p>
<p>The SVr4 menu library documentation specifies the <b>top_row</b> and <b>index_item</b> error value as -1 (which is the value of <b>ERR</b>).</p> <h2>AUTHORS</h2>
<p>Juergen Pfeifer. Manual pages and adaptation for new curses by Eric S. Raymond.</p> <h2>SEE ALSO</h2>
<p><b>ncurses</b>(3NCURSES), <b>menu</b>(3MENU)</p>
