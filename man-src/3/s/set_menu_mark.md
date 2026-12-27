---
title: "set_menu_mark(3)"
name: "set_menu_mark"
section: "3"
letter: "s"
url: "/docs/linux/man/3-set_menu_mark/"
description: "set_menu_mark, menu_mark – get and set the menu mark string"
---

<p><b>set_menu_mark</b>, <b>menu_mark</b> - get and set the menu mark string</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;menu.h&gt;
int set_menu_mark(MENU *menu, const char *mark);
const char *menu_mark(const MENU *menu);</code></pre><h2>DESCRIPTION</h2>
<p>In order to make menu selections visible on older terminals without highlighting or color capability, the menu library marks selected items in a menu with a prefix string.</p>
<p>The function <b>set_menu_mark</b> sets the mark string for the given menu. Calling <b>set_menu_mark</b> with a null menu item will abolish the mark string. Note that changing the length of the mark string for a menu while the menu is posted is likely to produce unhelpful behavior.</p>
<p>The default string is &quot;-&quot; (a dash). Calling <b>set_menu_mark</b> with a <i>non-</i>NULL menu argument will change this default.</p>
<p>The function <b>menu_mark</b> returns the menu's mark string (or <i>NULL</i> if there is none).</p> <h2>RETURN VALUE</h2>
<p>The function <b>menu_mark</b> returns a pointer (which may be <i>NULL</i>). It does not set <b>errno</b>.</p>
<p>The function <b>set_menu_mark</b> may return the following error codes:</p>
<dl> 
<dt><b>E_OK</b></dt> 
<dd>The routine succeeded.</dd> 
<dt><b>E_BAD_ARGUMENT</b></dt> 
<dd>Routine detected an incorrect or out-of-range argument.</dd> 
<dt><b>E_SYSTEM_ERROR</b></dt> 
<dd>System error occurred (see <b><a href="/docs/linux/man/3-errno/">errno</a></b>(3)).</dd>
</dl> <h2>PORTABILITY</h2>
<p>These routines emulate the System V menu library. They were not supported on Version 7 or BSD versions.</p> <h2>AUTHORS</h2>
<p>Juergen Pfeifer. Manual pages and adaptation for new curses by Eric S. Raymond.</p> <h2>SEE ALSO</h2>
<p><b>ncurses</b>(3NCURSES), <b>menu</b>(3MENU)</p>
