---
title: "set_item_term(3)"
name: "set_item_term"
section: "3"
letter: "s"
url: "/docs/linux/man/3-set_item_term/"
description: "menu_hook – set hooks for automatic invocation by applications"
---

<p><b>menu_hook</b> - set hooks for automatic invocation by applications</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;menu.h&gt;
int set_item_init(MENU *menu, Menu_Hook func);
Menu_Hook item_init(const MENU *menu);
int set_item_term(MENU *menu, Menu_Hook func);
Menu_Hook item_term(const MENU *menu);
int set_menu_init(MENU *menu, Menu_Hook func);
Menu_Hook menu_init(const MENU *menu);
int set_menu_term(MENU *menu, Menu_Hook func);
Menu_Hook menu_term(const MENU *menu);</code></pre><h2>DESCRIPTION</h2>
<p>These functions make it possible to set hook functions to be called at various points in the automatic processing of input event codes by <b>menu_driver</b>.</p>
<p>The function <b>set_item_init</b> sets a hook to be called at menu-post time and each time the selected item changes (after the change). <b>item_init</b> returns the current item init hook, if any (<i>NULL</i> if there is no such hook).</p>
<p>The function <b>set_item_term</b> sets a hook to be called at menu-unpost time and each time the selected item changes (before the change). <b>item_term</b> returns the current item term hook, if any (<i>NULL</i> if there is no such hook).</p>
<p>The function <b>set_menu_init</b> sets a hook to be called at menu-post time and just after the top row on the menu changes once it is posted. <b>menu_init</b> returns the current menu init hook, if any (<i>NULL</i> if there is no such hook).</p>
<p>The function <b>set_menu_term</b> sets a hook to be called at menu-unpost time and just before the top row on the menu changes once it is posted. <b>menu_term</b> returns the current menu term hook, if any (<i>NULL</i> if there is no such hook).</p> <h2>RETURN VALUE</h2>
<p>Routines that return pointers return <i>NULL</i> on error. Other routines return one of the following:</p>
<dl> 
<dt><b>E_OK</b></dt> 
<dd>The routine succeeded.</dd> 
<dt><b>E_SYSTEM_ERROR</b></dt> 
<dd>System error occurred (see <b><a href="/docs/linux/man/3-errno/">errno</a></b>(3)).</dd>
</dl> <h2>PORTABILITY</h2>
<p>These routines emulate the System V menu library. They were not supported on Version 7 or BSD versions.</p> <h2>AUTHORS</h2>
<p>Juergen Pfeifer. Manual pages and adaptation for new curses by Eric S. Raymond.</p> <h2>SEE ALSO</h2>
<p><b>ncurses</b>(3NCURSES), <b>menu</b>(3MENU)</p>
