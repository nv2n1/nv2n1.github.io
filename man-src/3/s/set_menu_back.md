---
title: "set_menu_back(3)"
name: "set_menu_back"
section: "3"
letter: "s"
url: "/docs/linux/man/3-set_menu_back/"
description: "menu_back, menu_fore, menu_grey, menu_pad, set_menu_back, set_menu_fore, set_menu_grey, set_menu_pad – color and attribute control for menus"
---

<p><b>menu_back</b>, <b>menu_fore</b>, <b>menu_grey</b>, <b>menu_pad</b>, <b>set_menu_back</b>, <b>set_menu_fore</b>, <b>set_menu_grey</b>, <b>set_menu_pad</b> - color and attribute control for menus</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;menu.h&gt;
int set_menu_fore(MENU *menu, chtype attr);
chtype menu_fore(const MENU *menu);
int set_menu_back(MENU *menu, chtype attr);
chtype menu_back(const MENU *menu);
int set_menu_grey(MENU *menu, chtype attr);
chtype menu_grey(const MENU *menu);
int set_menu_pad(MENU *menu, int pad);
int menu_pad(const MENU *menu);</code></pre><h2>DESCRIPTION</h2>
<p>The function <b>set_menu_fore</b> sets the foreground attribute of <i>menu</i>. This is the highlight used for selected menu items. <b>menu_fore</b> returns the foreground attribute. The default is <b>A_REVERSE</b>.</p>
<p>The function <b>set_menu_back</b> sets the background attribute of <i>menu</i>. This is the highlight used for selectable (but not currently selected) menu items. The function <b>menu_back</b> returns the background attribute. The default is <b>A_NORMAL</b>.</p>
<p>The function <b>set_menu_grey</b> sets the grey attribute of <i>menu</i>. This is the highlight used for un-selectable menu items in menus that permit more than one selection. The function <b>menu_grey</b> returns the grey attribute. The default is <b>A_UNDERLINE</b>.</p>
<p>The function <b>set_menu_pad</b> sets the character used to fill the space between the name and description parts of a menu item. <b>menu_pad</b> returns the given menu's pad character. The default is a blank.</p> <h2>RETURN VALUE</h2>
<p>These routines return one of the following:</p>
<dl> 
<dt><b>E_OK</b></dt> 
<dd>The routine succeeded.</dd> 
<dt><b>E_SYSTEM_ERROR</b></dt> 
<dd>System error occurred (see <b><a href="/docs/linux/man/3-errno/">errno</a></b>(3)).</dd> 
<dt><b>E_BAD_ARGUMENT</b></dt> 
<dd>Routine detected an incorrect or out-of-range argument.</dd>
</dl> <h2>PORTABILITY</h2>
<p>These routines emulate the System V menu library. They were not supported on Version 7 or BSD versions.</p> <h2>AUTHORS</h2>
<p>Juergen Pfeifer. Manual pages and adaptation for new curses by Eric S. Raymond.</p> <h2>SEE ALSO</h2>
<p><b>ncurses</b>(3NCURSES) and related pages whose names begin “menu_” for detailed descriptions of the entry points.</p>
